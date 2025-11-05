#!/usr/bin/env python3
"""
Analisador de Texto - Projeto Rápido
Analisa estatísticas detalhadas de qualquer texto
"""

import re
from collections import Counter
import datetime

class AnalisadorTexto:
    def __init__(self):
        self.texto = ""
        self.resultados = {}
    
    def receber_texto(self):
        """Recebe o texto do usuário"""
        print("📊 ANALISADOR DE TEXTO AVANÇADO")
        print("=" * 50)
        print("Cole ou digite seu texto (digite 'FIM' em uma linha vazia para terminar):")
        print("-" * 50)
        
        linhas = []
        while True:
            try:
                linha = input()
                if linha.strip().upper() == 'FIM':
                    break
                linhas.append(linha)
            except EOFError:
                break
        
        self.texto = '\n'.join(linhas)
        
        if not self.texto.strip():
            print("❌ Nenhum texto fornecido!")
            return False
        
        print(f"✅ Texto recebido ({len(self.texto)} caracteres)")
        return True
    
    def analisar_estatisticas(self):
        """Realiza análise completa do texto"""
        # Limpar e preparar texto
        texto_limpo = re.sub(r'[^\w\s]', '', self.texto.lower())
        palavras = texto_limpo.split()
        
        # Estatísticas básicas
        num_caracteres = len(self.texto)
        num_caracteres_sem_espaco = len(self.texto.replace(' ', '').replace('\n', ''))
        num_palavras = len(palavras)
        num_linhas = len([l for l in self.texto.split('\n') if l.strip()])
        
        # Análise de frases (split por .!?)
        frases = re.split(r'[.!?]+', self.texto)
        frases = [f.strip() for f in frases if f.strip()]
        num_frases = len(frases)
        
        # Palavras mais frequentes
        contador_palavras = Counter(palavras)
        palavras_mais_comuns = contador_palavras.most_common(10)
        
        # Palavra mais longa
        palavra_mais_longa = max(palavras, key=len) if palavras else ""
        
        # Médias
        media_palavras_por_frase = num_palavras / num_frases if num_frases > 0 else 0
        media_caracteres_por_palavra = num_caracteres_sem_espaco / num_palavras if num_palavras > 0 else 0
        
        # Salvar resultados
        self.resultados = {
            'caracteres_total': num_caracteres,
            'caracteres_sem_espaco': num_caracteres_sem_espaco,
            'palavras': num_palavras,
            'linhas': num_linhas,
            'frases': num_frases,
            'palavras_comuns': palavras_mais_comuns,
            'palavra_mais_longa': palavra_mais_longa,
            'media_palavras_frase': media_palavras_por_frase,
            'media_caracteres_palavra': media_caracteres_por_palavra,
            'timestamp': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
    def exportar_resultados(self):
        """Exporta resultados para arquivo"""
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"analise_texto_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("RELATÓRIO DE ANÁLISE DE TEXTO\n")
            f.write("=" * 40 + "\n")
            f.write(f"Data da análise: {self.resultados['timestamp']}\n\n")
            
            f.write("📈 ESTATÍSTICAS GERAIS:\n")
            f.write(f"• Total de caracteres: {self.resultados['caracteres_total']}\n")
            f.write(f"• Caracteres (sem espaços): {self.resultados['caracteres_sem_espaco']}\n")
            f.write(f"• Palavras: {self.resultados['palavras']}\n")
            f.write(f"• Linhas: {self.resultados['linhas']}\n")
            f.write(f"• Frases: {self.resultados['frases']}\n\n")
            
            f.write("📊 MÉDIAS:\n")
            f.write(f"• Palavras por frase: {self.resultados['media_palavras_frase']:.1f}\n")
            f.write(f"• Caracteres por palavra: {self.resultados['media_caracteres_palavra']:.1f}\n\n")
            
            f.write("🏆 PALAVRAS MAIS FREQUENTES:\n")
            for palavra, freq in self.resultados['palavras_comuns']:
                f.write(f"• '{palavra}': {freq} ocorrências\n")
            
            f.write(f"\n📏 PALAVRA MAIS LONGA: '{self.resultados['palavra_mais_longa']}' ")
            f.write(f"({len(self.resultados['palavra_mais_longa'])} caracteres)\n")
        
        return filename
    
    def exibir_resultados(self):
        """Exibe resultados formatados no terminal"""
        print("\n" + "=" * 50)
        print("📈 RESULTADOS DA ANÁLISE")
        print("=" * 50)
        
        print(f"📝 CARACTERES:")
        print(f"   • Total: {self.resultados['caracteres_total']}")
        print(f"   • Sem espaços: {self.resultados['caracteres_sem_espaco']}")
        
        print(f"\n🔤 ESTRUTURA:")
        print(f"   • Palavras: {self.resultados['palavras']}")
        print(f"   • Linhas: {self.resultados['linhas']}")
        print(f"   • Frases: {self.resultados['frases']}")
        
        print(f"\n📊 MÉDIAS:")
        print(f"   • Palavras/frase: {self.resultados['media_palavras_frase']:.1f}")
        print(f"   • Caracteres/palavra: {self.resultados['media_caracteres_palavra']:.1f}")
        
        print(f"\n🏆 TOP 5 PALAVRAS MAIS FREQUENTES:")
        for i, (palavra, freq) in enumerate(self.resultados['palavras_comuns'][:5], 1):
            print(f"   {i}. '{palavra}': {freq} vezes")
        
        print(f"\n📏 PALAVRA MAIS LONGA:")
        print(f"   '{self.resultados['palavra_mais_longa']}' ")
        print(f"   ({len(self.resultados['palavra_mais_longa'])} caracteres)")
        
        print("=" * 50)
    
    def executar_analise_completa(self):
        """Executa todo o fluxo de análise"""
        if not self.receber_texto():
            return
        
        print("\n🔄 Analisando texto...")
        self.analisar_estatisticas()
        
        self.exibir_resultados()
        
        # Oferecer exportação
        exportar = input("\n💾 Exportar resultados para arquivo? (s/n): ").lower()
        if exportar == 's':
            arquivo = self.exportar_resultados()
            print(f"✅ Resultados exportados para: {arquivo}")

def main():
    """Função principal"""
    print("Iniciando Analisador de Texto...")
    analisador = AnalisadorTexto()
    analisador.executar_analise_completa()
    
    print("\n🎉 Análise concluída! Obrigado por usar o Analisador!")

if __name__ == "__main__":
    main()