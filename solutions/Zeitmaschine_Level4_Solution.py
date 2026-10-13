def run(data):
        for z in range(9):
            for s in range(9):
                aktueller_wert = data[z][s]
                zeile_doppelt = data[z].count(aktueller_wert) > 1
                werte_aus_spalte = []
                for row in data:
                    werte_aus_spalte.append(row[s])
                spalte_doppelt= werte_aus_spalte.count(aktueller_wert) > 1
                werte_aus_block = []
                start_zeile = z // 3 * 3
                start_spalte = s // 3 * 3
                for i in range(start_zeile, start_zeile + 3):
                    for j in range(start_spalte, start_spalte + 3):
                        werte_aus_block.append(data[i][j])
                block_doppelt = werte_aus_block.count(aktueller_wert) > 1
                if zeile_doppelt and spalte_doppelt and block_doppelt:
                    return [z+1, s+1]