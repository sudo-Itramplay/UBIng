---
assignatura: EC
tags:
  - tipus/teoria
  - assignatura/EC
---

# Info d'Optimització

## Hazards
### Tipus de Hazards
  #### Structurals:
    - Quan hi ha conflictes d'ús d'un recurs
  #### Dades:
    - es necessita la informació que està sent calculada
      - Tipus de solucions:
        - Estàtiques :
          - reordenar el codi per tal que no hi hagi Stalls
            - Mai moure branch, fixar-se en que el codi segueixi tenint sentit
        - Dinamiques
          - Forwarding:
            - Afegir una unitat que s'encarregui de passar les dades, quan necessari des del exe per evitar stalls
            - Els tipus de forwarding més comuns són:
              - Ex⇒Mem ‒ Podem executar just despres de E sense haver d'esperar al WB
              - Mem⇒WB ‒ Podem executar just quan guardem a memòria i no esperar al WB
            - Per a que es pugui fer un forwarding s'ha de necessitar escriure a memòria, sinó no es pot fer ús del forwarding
  #### Control:
    - Quan hi ha un branch i la linia d'execucó seguent depen d'aquest
    - sense cap unit simplement es farà un stall fins saber el resultat necessari
    - Branch Prediction:
      - el cost del Stall és molt alt, per tant intentem predir què passarà amb el branch
      - Hi ha dos tipus⇒Taken i not Taken
      - Tipus de Prediccions:
        - Static
          - Basem predicció a la estadística:
            - Majoria forward branch no es compleix
            - Majoria Backward branch si
        - Dinàmic:
          - Ens basem segons es comporti :
            - Hi ha comportament local i temporal
            - Local: Si sol fer-ho passarà
            - Temporal: Si acaba de fer-ho passarà
      - Per això es crea el Branch Prediction Buffer
        - 1 bit predictor : si m'equivoco, casnvio
        - 2bit predictor: si ho fa dos cops, canvio
### Hazard Detection Unit
  - Identifica les situacions amb els posibles Hazards
  - S'inclou per a prevenir hazards
  - Aquesta introdueix stalls quan calgui, activa FWU, prediu salts
## Super Escalars
  ### Tipus Procesadors
    - CISC- Complex Instriction Set Computer
    - RISC-Reduced Instruction Set Computer
  ### Processadors Super Pipeline
    - Veiem que augmentant el número de subdivisions obtenim  millores de rendiment:
      - Super Pipeline: Dividim etapes en sub etapes
      - Grau super pipeline = Num sub Divisions
  ### Procesadors Super Escalars
    - Execució en Paralel d'instruccions
    - Les instruccions faràn ús de recursos separats (Varies unitats d'execució)
    - Això fa que poguem arribar a CPI < 1
    - A sobre és compatible amb el Pipeline
    #### Dispatch Unit
      - La que permet gestionar el paralelitzament d'instruccions:
      - Perquè no augmentem #UE?
        - Perque la Dispatch Unit té un disseny molt complex
        - Perquè el cost en espai de la Dispatch Unit és molt alt
        - Si posem més UE, i per tant més DU, els problemes de dependència es tornen encara més grans
        - INTENT DE SOLUCIÓ:
          - VLIW (Very Long Instruciton Word)
          - Això fa que hi hagi instruccions molt concretes, amb diferents operacions
          - Això farà introduir el Noop com instrucció
          - PROBLEMES DE LA SOLUCIó:
            - L'ample de bus
            - ineficients per tasques genèriques
            - Al ser molt eficaços en tasques simètriques resulten eficients en tasques multimedia
- Structural Hazards
  - What occurs when there are resource usage conflicts? — Conflicts of resource usage
- Data Hazards
  - What is required when data is being computed? — Necessary information being computed
  - What are the types of solutions for data hazards? — Static and Dynamic
- Static Solutions
  - What is the method to avoid stalls? — Reorganizing code to avoid stalls
  - What should not be moved to maintain code sense? — Branch
- Dynamic Solutions
  - What technique involves passing data to avoid stalls? — Forwarding
  - What are common types of forwarding? — Ex⇒Mem and Mem⇒WB
  - What must happen for forwarding to be possible? — Must write to memory
- Control Hazards
  - What occurs when the next execution line depends on a branch? — Stall until the necessary result is known
  - What is the purpose of branch prediction? — To reduce the cost of stalls
  - What are the two types of branch predictions? — Taken and Not Taken
  - What type of prediction is based on statistics? — Static prediction
  - What is the basis for dynamic prediction? — Behavior-based prediction
  - What is included for branch prediction? — Branch Prediction Buffer
  - What does a 1-bit predictor do? — If I’m wrong, I change
  - What does a 2-bit predictor do? — If it happens twice, I change
- Hazard Detection Unit
  - What identifies situations with possible hazards? — Hazard Detection Unit
  - What does this unit do to prevent hazards? — Introduces stalls when necessary, activates FWU, predicts branches
- Super Escalars
  - What are the types of processors? — CISC and RISC
  - What technique improves performance by increasing subdivisions? — Super Pipeline
  - What is the degree of super pipeline? — Number of subdivisions
  - What allows parallel execution of instructions? — Super Scalar Processors
  - What is the impact of using separate resources for instructions? — Achieves CPI < 1
  - What manages instruction parallelism? — Dispatch Unit
  - Why don't we increase the number of execution units? — Complex design of Dispatch Unit and high space cost
  - What is a potential solution for increasing units? — VLIW (Very Long Instruction Word)
  - What problem may arise from VLIW? — Bus width issues and inefficiencies in generic tasks
