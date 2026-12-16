# Parte 3

Usaria una una rama staging y una rama production.
La rama production debe esta protegida y solo se actualiza mediante pr de staging aprobados manualmente.

Crearia un workflow update-nova-spark.yml.

Este se ejecuta por repository_dispatch cuando se publica una nueva version, al final the release.yml de nova_spark si no hay errores.
Debe tener tambien un workflow_dispatch por si hubiera un error y no se ejecutase automaticamente.

update-nova-spark crea una rama aparte con la actualizacion y genera pr a staging.

En PR se ejecuta ci.yml y e2e.yml
Si pasan los test se hace merge a staging y se publica el nuevo artefacto, 
siempre que no sean cambios de version major.

En este ultimo caso se debe aprobar manualmente.

Cuando se hace el merge de la PR a staging o production se ejecuta databricks.yml

Este cambiaria el artefacto que use databricks segun fuera staging o production.
