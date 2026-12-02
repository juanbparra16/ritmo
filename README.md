# Ritmo

Tus metas y entrenos, día a día. Una sola página (`index.html`) que funciona como app en el iPhone y en el computador.

- **Sin configurar nada**, Ritmo guarda todo solo en el navegador donde lo abres.
- **Con Firebase** (gratis), entras con email y contraseña y tus datos se sincronizan entre el celular y el computador.

## 1. Publicar en GitHub Pages

En el repositorio: **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `(root)`**. Al minuto queda en `https://juanbparra16.github.io/<repositorio>/`.

## 2. Crear el proyecto de Firebase (una sola vez, ~10 min)

1. Entra a <https://console.firebase.google.com> con tu cuenta de Google y toca **Crear un proyecto**. Nombre: `ritmo`. Puedes desactivar Google Analytics.
2. **Authentication → Comenzar → Sign-in method → Correo electrónico/contraseña → Habilitar → Guardar.**
   En la misma pestaña, **Agregar proveedor nuevo → Google → Habilitar**, elige tu correo como "correo de asistencia" y **Guardar**. Así puedes entrar con cualquiera de los dos.
3. **Authentication → Configuración → Dominios autorizados → Agregar dominio:** `juanbparra16.github.io`.
4. **Firestore Database → Crear base de datos.** Ubicación: la que sugiera (por ejemplo `nam5`). Empieza en **modo de producción**.
5. En **Firestore → Reglas**, borra lo que hay, pega el contenido de [`firestore.rules`](firestore.rules) y toca **Publicar**. Así solo tú puedes leer y escribir tus datos.
6. **Configuración del proyecto (el engranaje) → General → Tus apps → ícono `</>` (Web).** Nombre: `ritmo`. No marques Hosting. Toca **Registrar app**.
7. Firebase te muestra un bloque `const firebaseConfig = { ... }`. Copia esos valores en [`firebase-config.js`](firebase-config.js) así:

   ```js
   window.RITMO_FIREBASE = {
     apiKey: "…",
     authDomain: "…",
     projectId: "…",
     storageBucket: "…",
     messagingSenderId: "…",
     appId: "…"
   };
   ```

   Estos valores no son secretos: identifican tu proyecto, y lo que protege tus datos son las reglas del paso 5.

### Sobre entrar con Google

- **Usa siempre el mismo método** con el mismo correo. Si creas la cuenta con contraseña y después entras con Google usando ese mismo Gmail, Firebase los une en la cuenta de Google y el inicio con contraseña puede dejar de servir (se recupera con "Olvidé mi contraseña").
- **En el iPhone, con la app agregada a inicio**, Apple a veces bloquea la ventana de Google. Si pasa, ahí usa email y contraseña (la app instalada no comparte la sesión con Safari). Entras una sola vez y queda guardada. Si Google te funciona en el iPhone, úsalo en todos lados; si no, quédate con email y contraseña en todos lados.

## 3. Instalar en el iPhone

Abre la dirección en **Safari → Compartir → Agregar a inicio**. Queda con el logo de Ritmo, a pantalla completa y abre aunque no tengas señal.

## Tus datos

- En el pie de la página de inicio está **Exportar copia** (descarga un `.json`) e **Importar**.
- Para pasar lo que tenías en la versión de Claude: allá no hay botón de exportar, así que la forma más simple es volver a crear tus metas aquí.

## Archivos

| Archivo | Para qué |
|---|---|
| `index.html` | La app completa |
| `firebase-config.js` | Tu configuración de Firebase (o `null` para usarla sin cuenta) |
| `firestore.rules` | Reglas de seguridad para pegar en Firebase |
| `manifest.webmanifest`, `icons/` | Nombre e ícono al instalarla |
| `sw.js` | Permite abrirla sin conexión |
