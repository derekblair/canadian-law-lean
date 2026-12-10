"""Shared rendering of generated Lean source (used by the M2 and M3 generators).

One implementation of string quoting, list literals, module headers and the
finite fingerprint/permutation uniqueness certificate, so every generated
corpus proves coordinate uniqueness by the same kernel-checked method.
"""
import json


def q(value):
    """A Lean string literal (JSON escaping is valid Lean string syntax)."""
    return json.dumps(value, ensure_ascii=False)


def lean_list(items):
    return '[' + ', '.join(items) + ']'


def numbers(values):
    return lean_list([str(v) for v in values])


def header(comment, *imports):
    return [comment, *('import ' + name for name in imports), '',
            'set_option maxRecDepth 100000', 'set_option maxHeartbeats 0', '']


def write_module(folder, name, lines):
    (folder / (name + '.lean')).write_text('\n'.join(lines) + '\n')


def fingerprint(language, key):
    value = 1 if language == 'en' else 2
    for byte in key.encode('utf8'):
        value = (value * 257 + byte) % 1000000007
    return value


def uniqueness_certificate(coordinates, chunk=24):
    """Lean lines proving `compactCoordinates.Nodup` for the given (language, key) list.

    The fingerprint is a separating function on this finite inventory (checked
    here and re-checked by the kernel); sorted chunks are merged by `mergeFuel`
    with a permutation proof at each node, and the final list is strictly
    increasing. Callers open `CanadianLaw.UniquenessCertificate` and tie
    `compactCoordinates` to their corpus.
    """
    all_codes = [fingerprint(*coordinate) for coordinate in coordinates]
    assert len(set(all_codes)) == len(coordinates), 'Finite fingerprint collision; select a different modulus.'
    lines = [
        '/-- A separating function on this finite inventory; no cryptographic axiom. -/',
        'def fingerprint (p : Language × String) : Nat :=',
        '  p.2.toUTF8.data.toList.foldl (fun h c => (h * 257 + c.toNat) % 1000000007)',
        '    (if p.1 = .en then 1 else 2)', '',
    ]
    chunks, codes, agrees, tree = [], [], [], []
    for offset in range(0, len(coordinates), chunk):
        index = offset // chunk
        part = coordinates[offset:offset + chunk]
        values = all_codes[offset:offset + chunk]
        name, code, agree = f'chunk{index:03}', f'codes{index:03}', f'agree{index:03}'
        sorted_name, perm = f'sorted{index:03}', f'perm{index:03}'
        chunks.append(name); codes.append(code); agrees.append(agree)
        coord_literal = lean_list([f'(.{lang}, {q(key)})' for lang, key in part])
        lines += [
            f'def {name} : List (Language × String) := {coord_literal}',
            f'def {code} : List Nat := {numbers(values)}',
            f'theorem {agree} : {name}.map fingerprint = {code} := by decide +kernel',
            f'def {sorted_name} : List Nat := {numbers(sorted(values))}',
            f'theorem {perm} : {sorted_name}.Perm {code} := by decide +kernel', '',
        ]
        tree.append((sorted_name, sorted(values), code, perm))
    merge_index = 0
    while len(tree) > 1:
        next_tree = []
        for i in range(0, len(tree), 2):
            if i + 1 == len(tree):
                next_tree.append(tree[i]); continue
            left, right = tree[i], tree[i + 1]
            name, equation, perm = f'merged{merge_index:03}', f'merge_agree{merge_index:03}', f'merge_perm{merge_index:03}'
            merge_index += 1
            values = sorted(left[1] + right[1])
            original = f'({left[2]} ++ {right[2]})'
            lines += [
                f'def {name} : List Nat := {numbers(values)}',
                f'theorem {equation} : mergeFuel {len(values)} {left[0]} {right[0]} = {name} := by decide +kernel',
                f'theorem {perm} : {name}.Perm {original} := by',
                f'  rw [← {equation}]',
                f'  exact (mergeFuel_perm {len(values)} {left[0]} {right[0]}).trans ({left[3]}.append {right[3]})', '',
            ]
            next_tree.append((name, values, original, perm))
        tree = next_tree
    final = tree[0]
    lines += [
        'def compactCoordinates : List (Language × String) := ' + ' ++ '.join(chunks),
        'def compactCodes : List Nat := ' + ' ++ '.join(codes), '',
        'theorem codes_agree : compactCoordinates.map fingerprint = compactCodes := by',
        '  simp only [compactCoordinates, compactCodes, List.map_append, ' + ', '.join(agrees) + ']', '',
        f'theorem sorted_increasing : strictlyIncreasing {final[0]} = true := by decide +kernel',
        'theorem codes_nodup : compactCodes.Nodup := by',
        f'  have h := {final[3]}.nodup (increasing_nodup {final[0]} sorted_increasing)',
        '  simpa only [compactCodes, List.append_assoc] using h', '',
        'theorem compact_nodup : compactCoordinates.Nodup := by',
        '  have h : (compactCoordinates.map fingerprint).Nodup := by',
        '    rw [codes_agree]', '    exact codes_nodup',
        '  exact List.Pairwise.of_map fingerprint',
        '    (fun a b (hn : fingerprint a ≠ fingerprint b) heq => hn (congrArg fingerprint heq)) h', '',
    ]
    return lines
