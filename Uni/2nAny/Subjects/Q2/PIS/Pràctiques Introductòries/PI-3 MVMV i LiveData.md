---
assignatura: PIS
tags:
  - tipus/practica
  - assignatura/PIS
---

# PI-3 MVMV i LiveData

## M-V-MV (Model - Vista - Model de Vista)
  - Què fa la Vista? — Determina la inclusió i aparença dels elements gràfics.
  - Què fa el Model de Vista — Adaptar les coses de Vista pel Model i les del Model per la Vista. A part de fer d'Expert d'informació per la vista
  - Què fa el model? — Conté la llògica de la app
  - Les activitats, a Android, actuen ==tant com a vista com controlador==
  - **Q:** Al fer, per exemple, canvis de rotació la activitat ==s'atura i destrueix creant-ne una nova==
    - Per aquesta raó fem ús — del model de vista.
    - Quan passa això, Android emmagatzema certa informació a un ==Bundle==
    - Bundle — Contenidor per passar informació entre components
    - Limitació principal del Bundle — Mida màxima de 1MB i ineficient
    - Per tant deixarem que el bundle emmagatzemi el que android cregui i nosaltres emmagatzemarem les dades de ==el model presentades a la vista== al ==model de vista==
### Model de Vista
  - els models de vista s'implementen fent ==extends==  de la classe ==ViewModel==
  - El Model de vista ha de tenir associat ==una activitat==
  - Al destruir-se la activitat asociada el MV — S'asociarà automaticament al crear-se una nova activitat (la mateixa amb algun canvi vull dir, no a qualsvol)
  - **Q:** Quan s'elimina un model de Vista?
    - quan s'invoca a finish() explicitament
    - Quan es clicka a retrocès i s'invoca implicitament a finish()
## Observadors
  - Android Sol tenir un únic thread d'execució
    - **Q:** Si alguna crida passa pel model, i aquest requereix un comput massa elevat — La app es penjarà
      - Per evitar aquesta situació es fa una comunicació ==asíncrona== amb un ==Patró Observable. NO OBSERVADOR==
      - Diferència entre Observador i observable — En Observable tant observador com observable són dades, no classes
      - Quina implementació fem a Android per al observable? — LiveData o MutableLiveData (Per al observer) i Observer per al observador i implementació per al observable.
      ### LiveData
        ```java
        // 📦 ViewModel (propietari del MutableLiveData)
        public class MyViewModel extends ViewModel {
            // 🖍️📋 Full original (modificable)
            private MutableLiveData<String> _text = new MutableLiveData<>("Hola");
        
            // 📖 Còpia enquadernada (només lectura)
            private LiveData<String> text = _text;
        
            public LiveData<String> getText() {
                return text;
            }
        
            public void actualitzarText(String nouText) {
                _text.setValue(nouText); // ✏️ Només el ViewModel pot modificar
            }
        }
        
        // 👀 Fragment (observa la còpia)
        public class MyFragment extends Fragment {
            private MyViewModel viewModel;
        
            @Override
            public void onViewCreated(@NonNull View view, @Nullable Bundle savedInstanceState) {
                viewModel = new ViewModelProvider(this).get(MyViewModel.class);
        
                viewModel.getText().observe(getViewLifecycleOwner(), new Observer<String>() {
                    @Override
                    public void onChanged(String text) {
                        // 📲 Aquí només podem LLEGIR el valor (textView.setText(text))
                    }
                });
            }
        }
        ```
        - **Explicació clau**:
        - El ViewModel exposa LiveData públic (getText()) però utilitza internament MutableLiveData per controlar els canvis.
        - El Fragment **observa** les dades però **no les modifica** directament.
- ![](https://remnote-user-data.s3.amazonaws.com/NgXXzSyRe9hMCQ82Wjm3PFhFu7h6HOSVt7CHEiL2Y6C4giKfPoNlaB_u9vwHP13t6smXpEjXZ5hj_QqAaZ-f8pdDahoforfwBDS_PjfBxdWDfSmtp75mPRY18KFQakvk.jpeg)
