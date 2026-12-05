# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "environment": {
# META       "environmentId": "d9872bd7-b249-8512-468a-72af5c2cc5de",
# META       "workspaceId": "00000000-0000-0000-0000-000000000000"
# META     }
# META   }
# META }

# CELL ********************

import json
from fabric_devops import AppLogger, FabricRestApi, PowerBiRestApi

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

items = FabricRestApi.list_workspace_items()

AppLogger.log_step('Items in this workspace')
for item in items:
    AppLogger.log_substep(f'{item['displayName']}.{item['type']}')

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
