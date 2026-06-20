"""
Algoritmo para Cálculo do Tempo Líquido de Monocondução.
Desenvolvido para atender às atividades da concessionária de transporte ferroviário.
"""

from typing import List, Tuple, Optional
import datetime


class MonoconducaoCalculator:
    @staticmethod
    def time_to_minutes(time_str: str) -> int:
        """
        Converte uma string de horário nos formatos "HHhMM", "HH:MM" ou "HHh" para minutos.
        Exemplos: "09h" -> 540, "15h33" -> 933, "10:20" -> 620
        """
        time_str = time_str.strip().lower()
        if 'h' in time_str:
            parts = time_str.split('h')
            hours = int(parts[0])
            minutes = int(parts[1]) if parts[1] else 0
        elif ':' in time_str:
            parts = time_str.split(':')
            hours = int(parts[0])
            minutes = int(parts[1])
        else:
            hours = int(time_str)
            minutes = 0
        return hours * 60 + minutes

    @staticmethod
    def minutes_to_string(minutes: int) -> str:
        """
        Converte minutos de volta para o formato de exibição padrão (HHhMM).
        """
        hours = minutes // 60
        mins = minutes % 60
        if mins == 0:
            return f"{hours:02d}h"
        return f"{hours:02d}h{mins:02d}"

    def calculate_net_monoconducao(
        self, 
        shift_start_str: str, 
        shift_end_str: str, 
        other_intervals_str: List[Tuple[str, str]]
    ) -> Tuple[int, List[Tuple[int, int]]]:
        """
        Calcula o tempo total líquido de monocondução (em minutos) e retorna os intervalos 
        em que o maquinista esteve de fato sozinho.
        
        Args:
            shift_start_str: Início da jornada do maquinista principal (ex: "09h")
            shift_end_str: Término da jornada do maquinista principal (ex: "15h33")
            other_intervals_str: Lista de tuplas contendo os intervalos de outros maquinistas
            
        Returns:
            Tuple[int, List[Tuple[int, int]]]: 
                - O tempo total líquido de monocondução em minutos.
                - A lista de intervalos disjuntos em minutos de monocondução ativa.
        """
        S = self.time_to_minutes(shift_start_str)
        E = self.time_to_minutes(shift_end_str)
        
        if S >= E:
            raise ValueError("O início da jornada deve ser anterior ao término.")

        # 1. Filtrar e limitar os intervalos dos outros maquinistas ao turno de A
        clipped_intervals: List[Tuple[int, int]] = []
        for s_str, e_str in other_intervals_str:
            s_val = self.time_to_minutes(s_str)
            e_val = self.time_to_minutes(e_str)
            
            # Limita o intervalo ao intervalo do turno [S, E]
            s_clipped = max(s_val, S)
            e_clipped = min(e_val, E)
            
            # Apenas considera se o intervalo de coparticipação for válido dentro do turno
            if s_clipped < e_clipped:
                clipped_intervals.append((s_clipped, e_clipped))
                
        # 2. Ordenar os intervalos de coparticipação pelo início
        clipped_intervals.sort(key=lambda x: x[0])
        
        # 3. Mesclar intervalos de coparticipação sobrepostos
        merged_coparticipations: List[Tuple[int, int]] = []
        for current in clipped_intervals:
            if not merged_coparticipations:
                merged_coparticipations.append(current)
            else:
                last_s, last_e = merged_coparticipations[-1]
                curr_s, curr_e = current
                if curr_s <= last_e:
                    # Sobreposição detectada, mescla expandindo o final
                    merged_coparticipations[-1] = (last_s, max(last_e, curr_e))
                else:
                    merged_coparticipations.append(current)
                    
        # 4. Computar os intervalos de monocondução (gaps onde não houve coparticipação)
        monoconducao_intervals: List[Tuple[int, int]] = []
        current_time = S
        
        for cop_start, cop_end in merged_coparticipations:
            if cop_start > current_time:
                monoconducao_intervals.append((current_time, cop_start))
            current_time = max(current_time, cop_end)
            
        if current_time < E:
            monoconducao_intervals.append((current_time, E))
            
        # 5. Calcular o tempo total de monocondução
        total_monoconducao_minutes = sum(end - start for start, end in monoconducao_intervals)
        
        return total_monoconducao_minutes, monoconducao_intervals


# --- TESTES UNITÁRIOS E EXEMPLO DE EXECUÇÃO ---

def run_tests():
    calc = MonoconducaoCalculator()
    
    print("Iniciando testes unitários...")
    
    # Caso 1: O cenário ilustrado na imagem (estimado proporcionalmente)
    # Turno: 09h00 (540) até 15h33 (933). Duração total = 393 minutos.
    # Outros maquinistas:
    # M1: [07h, 08h30] (Sem sobreposição)
    # M2: [08h, 10h] (Sobrepõe A das 09h às 10h)
    # M3: [10h20, 12h] (Sobrepõe A das 10h20 às 12h)
    # M4: [12h30, 14h] (Sobrepõe A das 12h30 às 14h)
    # M5: [13h50, 15h10] (Sobrepõe A e M4, das 13h50 às 15h10)
    # M6: [15h, 16h] (Sobrepõe A e M5, das 15h às 15h33)
    # M7: [15h15, 16h30] (Sobrepõe A, M5 e M6, das 15h15 às 15h33)
    
    outros_maquinistas = [
        ("07h", "08h30"),
        ("08h", "10h"),
        ("10h20", "12h"),
        ("12h30", "14h"),
        ("13h50", "15h10"),
        ("15h", "16h"),
        ("15h15", "16h30")
    ]
    
    total, intervalos = calc.calculate_net_monoconducao("09h", "15h33", outros_maquinistas)
    
    print("\n--- CASO DO DIAGRAMA ---")
    print(f"Turno do Maquinista A: 09h até 15h33 (Total: {933-540} minutos)")
    print(f"Tempo Líquido de Monocondução calculado: {total} minutos ({calc.minutes_to_string(total)})")
    print("Intervalos de Monocondução (Sozinho):")
    for s, e in intervalos:
        print(f"  - De {calc.minutes_to_string(s)} até {calc.minutes_to_string(e)} ({e - s} min)")
        
    # Verificação dos gaps esperados:
    # 1. 10h00 até 10h20 (20 min) -> Primeira transição/linha inclinada
    # 2. 12h00 até 12h30 (30 min) -> Segunda transição/linha inclinada
    # Total esperado = 50 minutos.
    assert total == 50, f"Erro no caso do diagrama: esperado 50 min, obtido {total}"
    assert len(intervalos) == 2, f"Erro nos intervalos: esperados 2 intervalos, obtidos {len(intervalos)}"
    assert intervalos[0] == (600, 620), f"Erro no 1º intervalo: {intervalos[0]}"
    assert intervalos[1] == (720, 750), f"Erro no 2º intervalo: {intervalos[1]}"
    print("✔ Caso do diagrama validado com sucesso!")

    # Caso 2: Totalmente sozinho
    total_sozinho, intervalos_sozinho = calc.calculate_net_monoconducao("09h", "12h", [])
    assert total_sozinho == 180
    assert len(intervalos_sozinho) == 1 and intervalos_sozinho[0] == (540, 720)
    print("✔ Caso Totalmente Sozinho validado com sucesso!")

    # Caso 3: Totalmente acompanhado (sem monocondução)
    total_acompanhado, intervalos_acompanhado = calc.calculate_net_monoconducao(
        "09h", "12h", [("08h30", "12h30")]
    )
    assert total_acompanhado == 0
    assert len(intervalos_acompanhado) == 0
    print("✔ Caso Totalmente Acompanhado validado com sucesso!")

    print("\nTodos os testes passaram!\n")


if __name__ == "__main__":
    run_tests()
