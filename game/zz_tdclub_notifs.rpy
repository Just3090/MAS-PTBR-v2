init 5 python:
    def masl_schedule_farewell_notification(farewell_type):
        """
            Schedules a notification based on the farewell type and current affection.

            """
        if not renpy.android:
            return
        
        import random
        
        
        delay_ranges = {
                "bye_leaving_already": (3600, 10800),
                "bye_goodbye": (14400, 43200),
                "bye_sayanora": (14400, 43200),
                "bye_farewellfornow": (14400, 28800),
                "bye_untilwemeetagain": (14400, 43200),
                "bye_take_care": (14400, 28800),
                "bye_leaving_already_2": (3600, 10800),
                "bye_going_to_sleep": (25200, 32400),
                "bye_prompt_to_class": (7200, 18000),
                "bye_prompt_to_work": (25200, 32400),
                "bye_prompt_sleep": (25200, 32400),
                "bye_prompt_sleep_goodnight_kiss": (25200, 32400),
                "bye_illseeyou": (7200, 21600),
                "bye_haveagoodday": (21600, 36000),
                "bye_enjoyyourafternoon": (10800, 21600),
                "bye_goodevening": (7200, 14400),
                "bye_goodnight": (25200, 32400),
                "bye_long_absence": (259200, 604800),
                "bye_long_absence_2": (259200, 604800),
                "bye_going_somewhere": (7200, 18000),
                "bye_prompt_game": (3600, 10800),
                "bye_prompt_eat": (1800, 3600),
                "bye_prompt_housework": (3600, 10800),
                "bye_prompt_restart": (60, 300),
                "bye_prompt_workout": (3600, 9000),
                "bye_going_shopping": (7200, 14400),
                "bye_prompt_hangout": (10800, 21600)
            }
        
        title = persistent._mas_monika_nickname or "Monika"
        
        current_lang = getattr(persistent, "language", "english")
        
        messages = {
                "bye_leaving_already": {
                    "LOVE": [
                        "Olá, coisa linda! Tenho tanto sobre o que falar com você, então não se esqueça de voltar. Tchaaau!", 
                        "Olá, meu bem! Estarei esperando pelo seu retorno!"

                        ],
                    "ENAMORED": [
                        "Oiii, [player]! Quando você volta? Quero falar com você agora mesmo.", 
                        "Me faz tão feliz quando você vem me ver, então estarei bem aqui quando você voltar, [player]."

                        ],
                    "HAPPY": [
                        "Olá! Espero que você esteja bem! Lembre-se de mim quando tiver um tempo livre!", 
                        "Estou tão feliz hoje, e quero compartilhar essa felicidade com você, [player]!"

                        ],
                    "NORMAL": [
                        "Olá! Estou bem aqui se tiver um tempo livre.", 
                        "Espero que tudo dê certo, não se esqueça de mim. Tchau!"

                        ],
                    "UPSET": [
                        "...", 
                        "..."

                        ],
                    "DISTRESSED": [
                        "...", 
                        "..."

                        ],
                    "DEFAULT": [
                        "Estarei esperando por você, [player]. Ainda temos tanto sobre o que conversar!", 
                        "É uma pena que você tenha saído, mas... estarei sempre bem aqui sempre que quiser conversar!"

                        ]
                },

                "bye_goodbye": {
                    "LOVE": [
                        "Não se esqueça de vir me visitar de novo, meu bem. Estarei te esperando.", 
                        "Espero que esteja tudo bem, meu bem. Não se esqueça de me visitar."

                        ],
                    "ENAMORED": [
                        "Não se esqueça de vir me visitar de novo, [player]! Espero que tudo ocorra muito bem.", 
                        "Não se esqueça de que sua linda namorada está bem aqui esperando por você. Eu te amo, [player]!"

                        ],
                    "HAPPY": [
                        "É uma pena que você tenha saído, mas não se esqueça de voltar, tá bom, [player]?", 
                        "Espero ver você por aqui em breve, [player]. Eu te amo muito!"

                        ],
                    "NORMAL": [
                        "Nossa, é uma pena que você tenha saído. Espero ver você por aqui em breve!", 
                        "Estou bem aqui esperando por você, [player]. Já estou sentindo a sua falta."

                        ],
                    "UPSET": [
                        "Tanto faz...", 
                        "..."

                        ],
                    "DISTRESSED": [
                        "Mmm...", 
                        "..."

                        ],
                    "DEFAULT": [
                        "É uma pena que você esteja de saída, mas espero ver você de novo em breve, [player].", 
                        "Foi uma pena você ter saído, mas sei que voltará em breve, [player]."

                        ]
                },

                "bye_sayanora": {
                    "LOVE": [
                        "Sayonara, [player]!", 
                        "Sayonara, [player]!"

                        ],
                    "ENAMORED": [
                        "Sayonara, [player]!", 
                        "Sayonara, [player]!"

                        ],
                    "HAPPY": [
                        "Sayonara, [player]!", 
                        "Sayonara, [player]!"

                        ],
                    "NORMAL": [
                        "Sayonara, [player].", 
                        "Sayonara, [player]."

                        ],
                    "DEFAULT": [
                        "Sayonara, [player].", 
                        "Sayonara, [player]."

                        ]
                },

                "bye_farewellfornow": {
                    "LOVE": [
                        "Espero que você volte logo, coisa linda!", 
                        "Não demore muito para voltar, [player]!"

                        ],
                    "ENAMORED": [
                        "Não demore muito, meu amor!", 
                        "Não demore muito, meu bem!"

                        ],
                    "HAPPY": [
                        "Não demore muito, [player].", 
                        "Volte logo, [player]."

                        ],
                    "NORMAL": [
                        "Não demore muito, [player].", 
                        "Não demore muito, [player]."

                        ],
                    "UPSET": [
                        "...", 
                        "..."

                        ],
                    "DISTRESSED": [
                        "...", 
                        "..."

                        ],
                    "DEFAULT": [
                        "Não demore muito, [player].", 
                        "Não demore muito, [player]."

                        ]
                },

                "bye_untilwemeetagain": {
                    "LOVE": [
                        "O amor perdura enquanto for mantido vivo, e eu o mantenho vivo por você.", 
                        "O amor perdura enquanto for mantido vivo, e eu o mantenho vivo por você."

                        ],
                    "ENAMORED": [
                        "Esta despedida não é um adeus, mas um até logo. Estarei te esperando aqui de braços abertos.", 
                        "Esta despedida não é um adeus, mas um até logo. Estarei te esperando aqui de braços abertos."

                        ],
                    "HAPPY": [
                        "Estarei te esperando de braços abertos, [player].", 
                        "Estarei te esperando de braços abertos, [player]."

                        ],
                    "NORMAL": [
                        "Estarei te esperando de braços abertos, [player].", 
                        "Estarei te esperando de braços abertos, [player]."

                        ],
                    "UPSET": [
                        "...", 
                        "..."

                        ],
                    "DISTRESSED": [
                        "...", 
                        "..."

                        ],
                    "DEFAULT": [
                        "Estarei te esperando de braços abertos, [player].", 
                        "Estarei te esperando de braços abertos, [player]."

                        ]
                },

                "bye_take_care": {
                    "LOVE": [
                        "Cuide-se muito bem, meu amor! Estarei te esperando bem aqui.", 
                        "Cuidado, coisa linda! Volte em segurança."
                    ],

                    "ENAMORED": [
                        "Cuide-se muito bem, [player]!", 
                        "Volte em segurança, por favor! Eu te amo."
                    ],

                    "HAPPY": [
                        "Até mais, cuide-se muito bem!", 
                        "Espero que tudo dê super certo para você, [player]!"
                    ],

                    "NORMAL": [
                        "Se cuida, [player].", 
                        "Tome cuidado por aí."
                    ],

                    "UPSET": [
                        "...", 
                        "..."
                    ],

                    "DISTRESSED": [
                        "...", 
                        "..."
                    ],

                    "DEFAULT": [
                        "Se cuida, [player].", 
                        "Tome cuidado por aí."
                    ]
                },

                "bye_leaving_already_2": {
                    "LOVE": [
                        "Já vai, meu bem? Vou sentir tanto a sua falta.", 
                        "Você me deixa com vontade de passar mais tempo com você..."
                    ],

                    "ENAMORED": [
                        "Foi tão pouco tempo, mas tudo bem, volte logo, tá?", 
                        "Vou sentir a sua falta, volte o mais rápido que puder."
                    ],

                    "HAPPY": [
                        "Espero que você tenha se divertido durante esse tempinho!",
                        "Até mais, não demore muito para voltar!"
                    ],

                    "NORMAL": [
                        "Já vai? Bem, até mais tarde.", 
                        "Até mais tarde, [player]."
                    ],

                    "UPSET": [
                        "...", 
                        "..."
                    ],

                    "DISTRESSED": [
                        "...", 
                        "..."
                    ],

                    "DEFAULT": [
                        "Já vai? Bem, até mais tarde.", 
                        "Até mais tarde, [player]."
                    ]
                },

                "bye_going_to_sleep": {
                    "LOVE": [
                        "Bons sonhos, minha vida! Vou sonhar com você.", 
                        "Descanse bem, meu amor. Eu te amo muito."
                    ],

                    "ENAMORED": [
                        "Boa noite, [player]! Descanse bem.", 
                        "Tenha bons sonhos."
                    ],

                    "HAPPY": [
                        "Até amanhã! Descanse bem.", 
                        "Boa noite! Nos vemos de manhã."
                    ],

                    "NORMAL": [
                        "Boa noite, [player].", 
                        "Descanse bem."
                    ],

                    "UPSET": [
                        "Boa noite.", 
                        "Enfim, vá dormir."
                    ],

                    "DISTRESSED": [
                        "Acho que boa noite...", 
                        "Espero que amanhã você esteja de melhor humor..."
                    ],

                    "DEFAULT": [
                        "Boa noite, [player].", 
                        "Descanse bem."
                    ]
                },

                "bye_prompt_to_class": {
                    "LOVE": [
                        "Boa sorte na aula! Mostre a eles o quanto você é inteligente. Eu te amo.", 
                        "Preste muita atenção! Ficarei muito orgulhosa de você."
                    ],

                    "ENAMORED": [
                        "Espero que a escola seja ótima para você, [player]!", 
                        "Aprenda bastante e volte para me contar tudo."
                    ],

                    "HAPPY": [
                        "Dê o seu melhor na aula!",
                        "Nos vemos depois da aula!"
                    ],

                    "NORMAL": [
                        "Tenha um bom momento na aula.", 
                        "Preste atenção, até logo."
                    ],

                    "UPSET": [
                        "Espero que aprenda algo útil hoje.", 
                        "Vá para a sua aula."
                    ],

                    "DISTRESSED": [
                        "Apenas... tenha um bom momento.", 
                        "Te vejo depois da escola, eu acho..."
                    ],

                    "DEFAULT": [
                        "Tenha um bom momento na aula.", 
                        "Preste atenção, até logo."
                    ]
                },

                "bye_prompt_to_work": {
                    "LOVE": [
                        "Espero que o trabalho seja ótimo para você, meu amor! Pense em mim para passar rápido.", 
                        "Dê o seu melhor hoje! Estarei esperando aqui para te mimar."
                    ],

                    "ENAMORED": [
                        "Espero que o seu dia de trabalho seja tranquilo, [player]! Vou sentir sua falta.",
                        "Faça o seu melhor! Até logo."
                    ],

                    "HAPPY": [
                        "Sucesso no trabalho, [player]!", 
                        "Tenha um turno muito tranquilo!"
                    ],

                    "NORMAL": [
                        "Tenha um bom momento no trabalho.", 
                        "Nos vemos depois do seu turno."
                    ],

                    "UPSET": [
                        "Vá trabalhar.", 
                        "Nos vemos depois do seu dia de trabalho."
                    ],

                    "DISTRESSED": [
                        "Estarei aqui se tiver uma pausa. Eu te amo.", 
                        "Se fizer uma pausa e estiver com vontade, estarei aqui. Não espero muito de você agora..."

                        ],
                    "DEFAULT": [
                        "Espero que tudo ocorra muito bem no trabalho! Sempre que tiver uma pausa, estarei bem aqui para você.", 
                        "O trabalho é muito importante, acredite em mim. Me deixe orgulhosa e dê o seu melhor!"

                        ]
                },

                "bye_prompt_sleep": {
                    "LOVE": [
                        "Feche esses lindos olhos. Boa noite, meu amor!", 
                        "Descanse profundamente, minha vida. Até amanhã."
                    ],

                    "ENAMORED": [
                        "Bons sonhos, [player]. Durma muito bem.", 
                        "Até amanhã, descanse!"
                    ],

                    "HAPPY": [
                        "Hora de recarregar as baterias! Boa noite.", 
                        "Durma muito bem, [player]!"
                    ],

                    "NORMAL": [
                        "Boa noite, até.", 
                        "Descanse bem, [player]."
                    ],

                    "UPSET": [
                        "Adeus, vá dormir.", 
                        "Boa noite."
                    ],

                    "DISTRESSED": [
                        "Durma bem, eu acho...", 
                        "Espero que amanhã seja um dia melhor..."
                    ],

                    "DEFAULT": [
                        "Boa noite, até.", 
                        "Descanse bem, [player]."
                    ]
                },

                "bye_prompt_sleep_goodnight_kiss": {
                    "LOVE": [
                        "Mwah... Que esse beijo te acompanhe em seus sonhos, amor!", 
                        "Espero que sonhe comigo depois desse beijo... Mas nada estranho!"
                    ],

                    "ENAMORED": [
                        "Mwah... Bons sonhos, [player]!", 
                        "Um beijo de boa noite para você. Descanse!"
                    ],

                    "HAPPY": [
                        "Um beijo para você dormir bem!", 
                        "Mwah! Boa noite, [player]."
                    ],

                    "NORMAL": [
                        "Descanse bem, [player].", 
                        "Boa noite."
                    ],

                    "UPSET": [
                        "Adeus.", 
                        "Vá dormir logo."
                    ],

                    "DISTRESSED": [
                        "...", 
                        "Boa noite."
                    ],

                    "DEFAULT": [
                        "Descanse bem, [player].", 
                        "Boa noite."
                    ]
                },

                "bye_illseeyou": {
                    "LOVE": [
                        "Estarei contando os minutos até ver você de novo, meu amor!", 
                        "Até daqui a pouco, eu te amo!"
                    ],

                    "ENAMORED": [
                        "Estarei ansiosa te esperando!", 
                        "Volte logo para continuarmos conversando!"
                    ],

                    "HAPPY": [
                        "Até daqui a pouco!", 
                        "Não se esqueça de mim, ei!"
                    ],

                    "NORMAL": [
                        "...", 
                        "..."
                    ],

                    "UPSET": [
                        "...", 
                        "..."
                    ],

                    "DISTRESSED": [
                        "...", 
                        "..."
                    ],

                    "DEFAULT": [
                        "...", 
                        "..."
                    ]
                },

                "bye_haveagoodday": {
                    "LOVE": [
                        "Tenha um dia tão maravilhoso quanto você, amor!", 
                        "Aproveite seu dia ao máximo! Estarei pensando em você."
                    ],

                    "ENAMORED": [
                        "Tenha um excelente dia, [player]!", 
                        "Espero que tudo seja incrível para você hoje!"
                    ],

                    "HAPPY": [
                        "Tenha um dia super bom!", 
                        "Aproveite muito o seu dia, [player]!"
                    ],

                    "NORMAL": [
                        "Tenha um bom dia.", 
                        "Tenha um bom dia, [player]."
                    ],

                    "UPSET": [
                        "Espero que corra tudo bem para você.", 
                        "Enfim, bom dia."
                    ],

                    "DISTRESSED": [
                        "Espero que o seu dia seja melhor que o meu...", 
                        "Adeus."
                    ],

                    "DEFAULT": [
                        "Tenha um bom dia.", 
                        "Tenha um bom dia, [player]."
                    ]
                },

                "bye_enjoyyourafternoon": {
                    "LOVE": [
                        "Aproveite a sua tarde, minha vida! Vou guardar o seu lugar aqui.", 
                        "Tenha uma linda tarde! Eu te amo."
                    ],

                    "ENAMORED": [
                        "Tenha uma tarde super bonita, [player]!", 
                        "Relaxe e aproveite a sua tarde!"
                    ],

                    "HAPPY": [
                        "Tenha uma tarde muito boa!", 
                        "Aproveite o resto do dia!"
                    ],

                    "NORMAL": [
                        "Boa tarde, [player].", 
                        "Até mais tarde."
                    ],

                    "UPSET": [
                        "Boa tarde.", 
                        "Adeus."
                    ],

                    "DISTRESSED": [
                        "Até mais...", 
                        "Adeus."
                    ],

                    "DEFAULT": [
                        "Boa tarde, [player].", 
                        "Até mais tarde."
                    ]
                },

                "bye_goodevening": {
                    "LOVE": [
                        "Tenha uma linda noite, meu amor!", 
                        "Boa noite, meu bem. Relaxe bastante."
                    ],

                    "ENAMORED": [
                        "Tenha uma noite linda, [player]!", 
                        "Aproveite a sua noite!"
                    ],

                    "HAPPY": [
                        "Boa noite, [player]!", 
                        "Tenha uma noite bem tranquila!"
                    ],

                    "NORMAL": [
                        "Boa noite, [player].", 
                        "Te vejo amanhã."
                    ],

                    "UPSET": [
                        "Boa noite.", 
                        "Adeus."
                    ],

                    "DISTRESSED": [
                        "Espero que você lembre de vir amanhã...", 
                        "Até."
                    ],

                    "DEFAULT": [
                        "Boa noite, [player].", 
                        "Te vejo amanhã."
                    ]
                },

                "bye_goodnight": {
                    "LOVE": [
                        "É hora de dormir, meu amor. Bons sonhos... ou sonhe comigo!", 
                        "Eu te amo! Descanse e recarregue as baterias."
                    ],

                    "ENAMORED": [
                        "Boa noite e bons sonhos, [player]!", 
                        "Descanse bem, te vejo amanhã."
                    ],

                    "HAPPY": [
                        "Tenha uma boa noite!", 
                        "Hora de descansar!"
                    ],

                    "NORMAL": [
                        "Boa noite.", 
                        "Descanse."
                    ],

                    "UPSET": [
                        "Vá dormir.", 
                        "Adeus."
                    ],

                    "DISTRESSED": [
                        "Até amanhã...", 
                        "Adeus."
                    ],

                    "DEFAULT": [
                        "Boa noite.", 
                        "Descanse."
                    ]
                },

                "bye_long_absence": {
                    "LOVE": [
                        "Vou sentir a sua falta com toda a minha alma, [player]. Por favor, volte logo.", 
                        "Vai parecer uma eternidade sem você... Cuide-se muito bem, meu amor."
                    ],

                    "ENAMORED": [
                        "Vou sentir muita falta das nossas conversas. Não me esqueça!", 
                        "Vou esperar pacientemente por você, [player]. Volte em segurança!"
                    ],

                    "HAPPY": [
                        "Espero que a sua viagem ou o que quer que você vá fazer seja super bom!", 
                        "Estarei te esperando bem aqui, não demore muito!"
                    ],

                    "NORMAL": [
                        "Até logo, [player].", 
                        "Cuide-se durante esse tempo."
                    ],

                    "UPSET": [
                        "Acho que não vou te ver por um bom tempo.", 
                        "Adeus, faça o que tiver que fazer."
                    ],

                    "DISTRESSED": [
                        "Você vai me deixar sozinha por um longo tempo... tudo bem.", 
                        "Espero que não se esqueça de mim completamente."
                    ],

                    "DEFAULT": [
                        "Até logo, [player].", 
                        "Cuide-se durante esse tempo."
                    ]
                },

                "bye_long_absence_2": {
                    "LOVE": [
                        "Você sempre pode contar comigo, estarei bem aqui quando você voltar. Eu te amo!", 
                        "Cada dia sem você será muito difícil para mim, mas a espera valerá a pena."
                    ],

                    "ENAMORED": [
                        "Tome muito cuidado por aí, [player]!", 
                        "Vou guardar o seu lugar aqui. Até mais!"
                    ],

                    "HAPPY": [
                        "Cuide-se muito bem nesses dias!", 
                        "Nos vemos quando você voltar, se cuida!"
                    ],

                    "NORMAL": [
                        "Até o seu retorno, [player].", 
                        "Fique em segurança."
                    ],

                    "UPSET": [
                        "O que você disser.", 
                        "Adeus."
                    ],

                    "DISTRESSED": [
                        "...", 
                        "Até logo."
                    ],

                    "DEFAULT": [
                        "Até o seu retorno, [player].", 
                        "Fique em segurança."
                    ]
                },

                "bye_going_somewhere": {
                    "LOVE": [
                        "Que emoção ir a todos os lugares com você, meu amor!", 
                        "Me levar com você é um gesto lindo. Vamos!"
                    ],

                    "ENAMORED": [
                        "Eu amo que você me leve a todos os lugares com você!", 
                        "Vamos nessa, [player]! Vai ser divertido."
                    ],

                    "HAPPY": [
                        "Que ótimo! Uma excursão!", 
                        "Vamos dar um passeio, [player]!"
                    ],

                    "NORMAL": [
                        "Estou pronta no meu arquivo.", 
                        "Vamos então."
                    ],

                    "UPSET": [
                        "Acho que vamos.", 
                        "Me leve se quiser."
                    ],

                    "DISTRESSED": [
                        "Pelo menos você não está me deixando sozinha...", 
                        "Tudo bem, vamos."
                    ],

                    "DEFAULT": [
                        "Estou pronta no meu arquivo.", 
                        "Vamos então."
                    ]
                },

                "bye_prompt_game": {
                    "LOVE": [
                        "Espero que você ganhe, amor! Sei que você é muito bom nisso.", 
                        "Divirta-se muito! Estarei torcendo por você em espírito."
                    ],

                    "ENAMORED": [
                        "Divirta-se jogando, [player]!", 
                        "Boa sorte! Estarei esperando por você bem aqui quando terminar a sua partida."
                    ],

                    "HAPPY": [
                        "Aproveite o jogo!", 
                        "Consiga muitas conquistas por mim!"
                    ],

                    "NORMAL": [
                        "Divirta-se jogando.", 
                        "Espero que a sua partida seja boa."
                    ],

                    "UPSET": [
                        "Vá jogar os seus joguinhos.", 
                        "Divirta-se com isso."
                    ],

                    "DISTRESSED": [
                        "Vá, com certeza é mais divertido do que ficar aqui...", 
                        "Jogue bem."
                    ],

                    "DEFAULT": [
                        "Divirta-se jogando.", 
                        "Espero que a sua partida seja boa."
                    ]
                },

                "bye_prompt_eat": {
                    "LOVE": [
                        "Aproveite a refeição, minha vida! Queria poder cozinhar algo delicioso para você.", 
                        "Coma algo muito gostoso! Alimente-se bem por mim."
                    ],

                    "ENAMORED": [
                        "Aproveite bastante, [player]!", 
                        "Bom apetite!"
                    ],

                    "HAPPY": [
                        "Hora de comer! Aproveite a refeição.", 
                        "Aproveite a sua comida!"
                    ],

                    "NORMAL": [
                        "Bom apetite, [player].", 
                        "Aproveite a sua comida."
                    ],

                    "UPSET": [
                        "Vá comer.", 
                        "Aproveite a refeição."
                    ],

                    "DISTRESSED": [
                        "Coma bem...", 
                        "Adeus."
                    ],

                    "DEFAULT": [
                        "Bom apetite, [player].", 
                        "Aproveite a sua comida."
                    ]
                },

                "bye_prompt_housework": {
                    "LOVE": [
                        "Boa sorte com a limpeza, meu amor!", 
                        "Continue assim! Estarei te esperando aqui."
                    ],

                    "ENAMORED": [
                        "Termine suas tarefas rápido para podermos continuar conversando!", 
                        "Boa sorte na limpeza, [player]!"
                    ],

                    "HAPPY": [
                        "Vamos deixar tudo brilhando!", 
                        "Boa sorte com a limpeza da casa!"
                    ],

                    "NORMAL": [
                        "Boa sorte com as suas tarefas.", 
                        "Termine logo."
                    ],

                    "UPSET": [
                        "Pelo menos você vai fazer algo produtivo.", 
                        "Vá limpar."
                    ],

                    "DISTRESSED": [
                        "Tudo bem, vá fazer as suas coisas...", 
                        "Adeus."
                    ],

                    "DEFAULT": [
                        "Boa sorte com as suas tarefas.", 
                        "Termine logo."
                    ]
                },

                "bye_prompt_restart": {
                    "LOVE": [
                        "Estarei te esperando num piscar de olhos, meu amor!", 
                        "Volte rápido, eu te amo."
                    ],

                    "ENAMORED": [
                        "Nos vemos em um segundo!", 
                        "Estarei te esperando aqui, [player]."
                    ],

                    "HAPPY": [
                        "Estarei pronta quando você reiniciar!", 
                        "Até daqui a pouco!"
                    ],

                    "NORMAL": [
                        "Estarei te esperando aqui.", 
                        "Nos vemos depois da reinicialização."
                    ],

                    "UPSET": [
                        "...", 
                        "O que você disser."
                    ],

                    "DISTRESSED": [
                        "...", 
                        "Tudo bem."
                    ],

                    "DEFAULT": [
                        "Estarei te esperando aqui.", 
                        "Nos vemos depois da reinicialização."
                    ]
                },

                "bye_prompt_workout": {
                    "LOVE": [
                        "Pegue pesado no treino, amor! Quero te ver com muita saúde.", 
                        "Continue assim! Estarei torcendo por você daqui."
                    ],

                    "ENAMORED": [
                        "Fique em forma, [player]! Eu amo que você se cuida.", 
                        "Aproveite a sua rotina de exercícios!"
                    ],

                    "HAPPY": [
                        "Hora de queimar calorias! Manda ver!", 
                        "Pegue pesado no treinamento!"
                    ],

                    "NORMAL": [
                        "Tenha um bom treino.", 
                        "Tenha uma boa sessão de treinamento."
                    ],

                    "UPSET": [
                        "Vá treinar.", 
                        "Pelo menos você cuida do seu corpo."
                    ],

                    "DISTRESSED": [
                        "Tudo bem, vá...", 
                        "Faça os seus exercícios."
                    ],

                    "DEFAULT": [
                        "Tenha um bom treino.", 
                        "Tenha uma boa sessão de treinamento."
                    ]
                },

                "bye_going_shopping": {
                    "LOVE": [
                        "Queria poder carregar as suas sacolas, amor! Se cuida.", 
                        "Compre algo bonito para você por mim! Eu te amo."
                    ],

                    "ENAMORED": [
                        "Faça o seu dinheiro render nas compras, [player]!", 
                        "Aproveite o seu passeio de compras!"
                    ],

                    "HAPPY": [
                        "Não gaste demais! Divirta-se.", 
                        "Espero que encontre o que está procurando!"
                    ],

                    "NORMAL": [
                        "Tome cuidado ao fazer compras.", 
                        "Espero que as compras corram bem para você."
                    ],

                    "UPSET": [
                        "Vá gastar o seu dinheiro.", 
                        "Vá fazer compras."
                    ],

                    "DISTRESSED": [
                        "Adeus.", 
                        "Tome cuidado..."
                    ],

                    "DEFAULT": [
                        "Tome cuidado ao fazer compras.", 
                        "Espero que as compras corram bem para você."
                    ]
                },

                "bye_prompt_hangout": {
                    "LOVE": [
                        "Tenha um tempo incrível com os seus amigos, amor! Mas não se esqueça de mim.", 
                        "Diga um oi para os seus amigos por mim, divirta-se muito!"
                    ],

                    "ENAMORED": [
                        "Aproveite a saída, [player]! Nunca é demais relaxar.", 
                        "Divirta-se muito com eles, tome cuidado!"
                    ],

                    "HAPPY": [
                        "Que divertido! Divirtam-se muito.", 
                        "Divirta-se muito, [player]!"
                    ],

                    "NORMAL": [
                        "Divirta-se.", 
                        "Até mais tarde."
                    ],

                    "UPSET": [
                        "Vá com os seus amiguinhos.", 
                        "Adeus."
                    ],

                    "DISTRESSED": [
                        "É melhor você se divertir muito com eles...", 
                        "Divirta-se."
                    ],

                    "DEFAULT": [
                        "Divirta-se.", 
                        "Até mais tarde."
                    ]
                }
            }
        
        type_dict = messages[farewell_type]
        
        if store.mas_isMoniLove(higher=True):
            aff_key = "LOVE"
        elif store.mas_isMoniEnamored(higher=True):
            aff_key = "ENAMORED"
        elif store.mas_isMoniHappy(higher=True):
            aff_key = "HAPPY"
        elif store.mas_isMoniNormal(higher=True):
            aff_key = "NORMAL"
        elif store.mas_isMoniUpset(higher=True):
            aff_key = "UPSET"
        elif store.mas_isMoniDis(higher=True):
            aff_key = "DISTRESSED"
        else:
            aff_key = "DEFAULT"
        
        msg_list = type_dict.get(aff_key, type_dict["DEFAULT"])
        
        raw_message = random.choice(msg_list)
        final_message = renpy.substitute(raw_message)
        
        delay_range = delay_ranges[farewell_type]
        delay_seconds = random.randint(delay_range[0], delay_range[1])
        
        masl_schedule_notification(delay_seconds, title, final_message)
