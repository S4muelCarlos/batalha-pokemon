import requests
import random



while True:
    nome = input("\nDigite o nome do Pokémon (ou 'sair' para encerrar): ")
    if nome.lower() == "sair":
        print("Encerrando o programa. Até mais!")
        break
    else:
        def pegar_pokemon(nome):
                        url = f"https://pokeapi.co/api/v2/pokemon/{nome.lower()}"
                        resposta = requests.get(url)

                        if resposta.status_code == 200:
                            return resposta.json()
                           

while True:
    def pegar_tipo_pokemon(url_tipo):
        resposta = requests.get(url_tipo)
        if resposta.status_code == 200:
            return resposta.json()

def buscar_pokemon(nome):
    url = f"https://pokeapi.co/api/v2/pokemon/{nome.lower()}"
    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()
        print(f"\nNome: {dados['name'].title()}")
        print(f"ID: {dados['id']}")
        print("Tipos:")
        for t in dados["types"]:
            print(f" - {t['type']['name'].title()}")
        print("Habilidades:")
        for h in dados["abilities"]:
            print(f" - {h['ability']['name'].title()}")
    else:
        print("Pokémon não encontrado!")
      
    pokemon1 = pegar_pokemon(nome)
   
tipo_pokemon1 = pegar_tipo_pokemon(pokemon1['types'][0]['type']['url'])

print(tipo_pokemon1['damage_relations']['double_damage_to'])
break
    # buscar_pokemon(nome)
print('Bem-vindo ao jogo de batalha Pokémon!')

pokdef= input ('Qual o Pokemon de defesa? ')
if pokdef == Gerirock:
        print('Gerirock é um Pokémon de defesa forte! Você está preparado para a batalha!')
else:
        print('Pokémon de defesa não reconhecido!')
    
pokata= input ('Qual o Pokemon de ataque? ')
if pokata == Palkia:
        print('Palkia é um Pokémon de ataque poderoso! Você está pronto para atacar!')
else:
        print('Pokémon de ataque não reconhecido!')


inimigos= print('Seus inimigos são:Pikachu e Charizard!')

pikat = input('Pikachu ataca! O que você faz? 1/2/3/4 (1=Atacar, 2=Defender, 3=Usar Item, 4=Fugir): ')
if pikat == '1':
        print("Você atacou Pikachu!")
        for i in range (250):
            if i == 100:  # Simulando um ataque bem-sucedido
                print('Ataque bem-sucedido!')
                if i == 120-200:
                    print('Pikachu foi derrotado! Porém... Você perdeu 100 de HP! Sobramdo 100 de HP!')
elif pikat == '2':
        print("Você se defendeu! Pikachu não conseguiu atacar. Sobrou 200 de HP!")
elif pikat == '3':
        print("Você usou um item! Sobrou 200 de HP!")
elif pikat == '4':
        print("Você fugiu da batalha! Seu medroso!")
else:
        print("Opção inválida!")

charat = input('Agora é a vez de Charizard! Ele usa sua habilidade de fogo! Defesa de Charizard é 180! O que você faz? 1/2/3/4 (1=Atacar, 2=Defender, 3=Usar Item, 4=Fugir): ')
if charat == '1':
        print("Você atacou Charizard!")
        if Regirock_Ataque >120:
            print('Ataque bem-sucedido!')  
            print('Charizard perdeu uma enorme quantidade de defesa! Crítico!') 
        elif Regirock_Ataque <120:
            print('Charizard recebeu dano normal, mas ainda está de pé!')
        elif charat == '2':
                     print("Você se defendeu! Porque fez isso?... Sobrou 200 de HP!")
        elif charat == '3':
                print("Você usou um item! Sobrou 200 de HP!")
        elif charat == '4':
                print("Você fugiu da batalha! Seu medroso!")

                print('Habilidade Especial carregada! Você pode atacar duas vezes seguidas!')
                final = input('Selecione 1 para atacar Pikachu e 2 para atacar Charizard: ')
                if final == '1':
                    print('Você atacou Pikachu novamente e o derrotou de vez! Parabéns!')
                    print('Agora você pode atacar Charizard novamente! Selecione 2 para atacar Charizard: ')
                    print('Você derrotou todos os inimigos! Parabéns, você venceu a batalha!')

                elif final == '2':
                    print('Você atacou Charizard novamente e o derrotou de vez! Parabéns!')
                    print('Agora você pode atacar Pikachu novamente! Selecione 1 para atacar Pikachu: ')
                    print('Você derrotou todos os inimigos! Parabéns, você venceu a batalha!')

           