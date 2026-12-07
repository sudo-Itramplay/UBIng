---
assignatura: PIS
tags:
  - tipus/practica
  - assignatura/PIS
---

# PI-4 Vistes Reciclables

## Vistes Reciclables
  - La vista a Android es basa en ==Layouts==  per exemple — LinearLayout
  - Si es vol fer una llista dinàmica MOLT GRAN, és bona idea fer servir un LinearLayot? Què s'ha de fer? — Uso un RecyclerView per a una llista dinàmica molt gran, ja que és molt més eficient que un LinearLayout.
  - Per mostrar llistes amb número dinàmic d'elements tenim — ListView i RecyclerView
  - El Recycles View té la capacitat de ==Reciclar objectes==  de tpus ==View==
  - ListView crea tants== view com elements necessitem==
  - Perquè es faria servir una ListView? — Per llistes amb nombres petits i finits de dades. És més fàcil d'implementar
  - ![](https://remnote-user-data.s3.amazonaws.com/w1WFAqwELVel_QredgfvAymgHnrNYtBGKeEhEbZESH3l4Rtpb7AfHl8nEdtPW-PTpfple1XwcATTKrMxXZQeFS7ZPpHv_5w0JQUidyYKgyGMm85W-WshFFh29McX79Hc.jpeg)
  ### RecyclerView
    - **Q:** Mètodes o atributs principals
      - Adapter
      - LayoutManager
      - ViewHolder
    - Els elements són — View Holders
    - Els ViewHolders seràn instàncies a una classe concreta, a la que accedirem fent — RecyclerView.ViewHolder què té un atribut View amb la disposició
    - **Q:** Els Adapter
      - per implementar la Lògica de creació dels ViewHolders
      - el binding de les dades als atributs
    - Els LayoutManager que defineix — Com es mostren els elements amb dues sub classes LinearLayoutManager per horitz. o Vert i GridLayoutManager per a graella
- ---
#### **📦 RecyclerView**
- **Funcionalitat**: Mostra llistes/grids eficients amb **elements dinàmics**.
- ---
#### **🔧 Components Principals**:
- 1. **Adapter** (📇)
  - **Q:** **Lògica** — Crea i enllaça dades als **ViewHolders**.
    - **Mètodes clau**:
      ```java
      onCreateViewHolder() // Crea ViewHolders
      onBindViewHolder()   // Enllaça dades a un ViewHolder
      getItemCount()       // Retorna nombre d'elements
      ```
- 2. **LayoutManager** (🗂️)
  - **Q:** **Lògica** — Defineix com es mostren els elements
    - LinearLayoutManager: Llista **vertical/horizontal**.
    - GridLayoutManager: Graella (ex: 2 columnes).
  - **Exemple**:
    ```java
    recyclerView.setLayoutManager(new LinearLayoutManager(context));
    ```
- 3. **ViewHolder** (🖼️)
  - **Lògica** — Instància que representa **un element de la llista**.
  - **Estructura**:
    ```java
    class MyViewHolder extends RecyclerView.ViewHolder {
        // 🔗 Referències a vistes (ex: TextView)
        public MyViewHolder(View itemView) {
            super(itemView);
            textView = itemView.findViewById(R.id.textView);
        }
    }
    ```
- ---
#### **⚙️ Exemple Integrat (Java)**:

```java
// 1️⃣ Classe ViewHolder
public class MyViewHolder extends RecyclerView.ViewHolder {
    TextView textView;
    public MyViewHolder(View itemView) {
        super(itemView);
        textView = itemView.findViewById(R.id.textView);
    }
}

// 2️⃣ Adapter (📇)
public class MyAdapter extends RecyclerView.Adapter<MyViewHolder> {
    private List<String> dades;

    public MyAdapter(List<String> dades) {
        this.dades = dades;
    }

    @Override
    public MyViewHolder onCreateViewHolder(ViewGroup parent, int viewType) {
        View vista = LayoutInflater.from(parent.getContext())
            .inflate(R.layout.item_llista, parent, false);
        return new MyViewHolder(vista); // 🏭 Crea ViewHolder
    }

    @Override
    public void onBindViewHolder(MyViewHolder holder, int posicio) {
        holder.textView.setText(dades.get(posicio)); // 🔄 Enllaça dades
    }

    @Override
    public int getItemCount() {
        return dades.size();
    }
}

// 3️⃣ Fragment/Activity (👀)
public class MyFragment extends Fragment {
    @Override
    public void onViewCreated(View view, Bundle savedInstanceState) {
        RecyclerView recyclerView = view.findViewById(R.id.recyclerView);
        recyclerView.setLayoutManager(new LinearLayoutManager(getContext())); // 🗂️ Vertical
        recyclerView.setAdapter(new MyAdapter(Arrays.asList("Element 1", "Element 2")));
    }
}
```

- ---
#### **🔑 Punts Clau**:
- **ViewHolders**: Instàncies de la teva classe (ex: MyViewHolder), amb accés a les vistes de cada element (itemView).
- **Adapter**: Fàbrica de ViewHolders i encarregat d'**enllaçar dades**.
- **LayoutManager**: Decideix l'estructura (ex: GridLayoutManager(2) per 2 columnes).
