echo [PASSO 2] Sincronizando com GitHub...
:: Configura o Git para ignorar mudanças de quebra de linha (evita os avisos chatos)
git config core.autocrlf false

:: Garante que estamos na branch main
git branch -M main

:: Adiciona apenas o arquivo da lista (evita enviar lixo por engano)
git add record_afiliadas.m3u
git commit -m "Lista atualizada: %date% %time%"

:: Envia para o servidor
git push origin main

echo ======================================================
echo    SUCESSO! ELETROVISION IPTV ONLINE.
echo ======================================================
pause