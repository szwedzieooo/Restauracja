<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <title>Menu Mojej Restauracji</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-100 p-10">

    <div class="max-w-2xl mx-auto bg-white p-6 rounded-lg shadow-lg">
        <h1 class="text-2xl font-bold mb-4">🍴 Menu Naszej Restauracji</h1>
        
        <button onclick="pobierzMenu()" class="bg-blue-500 text-white px-4 py-2 rounded mb-6 hover:bg-blue-600">
            🔄 Odśwież menu
        </button>

        <div id="lista-dan" class="space-y-3">
            <p class="text-gray-500">Ładowanie menu...</p>
        </div>
    </div>

    <script>
        async function pobierzMenu() {
            try {
                const odpowiedz = await fetch('http://127.0.0.1:8000/menu');
                const dania = await odpowiedz.json();
                
                const kontener = document.getElementById('lista-dan');
                kontener.innerHTML = ''; // Wyczyść listę

                dania.forEach(danie => {
                    kontener.innerHTML += `
                        <div class="flex justify-between p-3 border-b bg-gray-50 rounded shadow-sm">
                            <span class="font-medium">${danie.nazwa}</span>
                            <span class="text-blue-600 font-bold">${danie.cena} PLN</span>
                        </div>
                    `;
                });
            } catch (error) {
                console.error('Błąd:', error);
                document.getElementById('lista-dan').innerHTML = '<p class="text-red-500">Nie można połączyć się z FastAPI! Sprawdź czy serwer działa.</p>';
            }
        }

        // Pobierz dane od razu po otwarciu strony
        pobierzMenu();
    </script>
</body>
</html>