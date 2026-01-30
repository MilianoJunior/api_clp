# criar o serviço windows
# pyinstaller --noconsole --onefile --name CLPReader interface.py
# baixar o programa https://github.com/winsw/winsw/releases
# salvar na mesma pasta do executável o arquivo CLPReaderService.xml
'''
Criar arquivo xml
<service>
<id>CLPReader</id>
<name>CLPReader Service</name>
<description>Serviço para leitura de CLP via Modbus TCP</description>
<executable>C:\projetos\EngeGOM\12_API\dist\CLPReader.exe</executable>
<startmode>Automatic</startmode>
<log mode="rotate">
<logpath>C:\projetos\EngeGOM\12_API\dist\</logpath>
<sizeThreshold>10240</sizeThreshold>
<keepFiles>5</keepFiles>
</log>
<onfailure action="restart" delay="10 sec"/>
</service>
'''
# cd C:\projetos\EngeGOM\12_API\dist
# CLPReaderService.exe install
# CLPReaderService.exe start
# netsh advfirewall firewall add rule name="CLP Reader API" dir=in action=allow protocol=TCP localport=8010
# deletar o serviço
# CLPReaderService.exe uninstall
# CLPReaderService.exe stop
# CLPReaderService.exe delete
# CLPReaderService.exe install
# CLPReaderService.exe start
# sc delete CLPReader

