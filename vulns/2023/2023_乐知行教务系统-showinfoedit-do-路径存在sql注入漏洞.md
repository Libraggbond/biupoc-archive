---
title: 乐知行教务系统 /showInfoEdit.do 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 乐知行教务系统
published: '2023-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1R7AcU85LlBafT-dHmbfTjDHb7rlq81MqePoX35RFnO4fM6yMiFQw5t32HgeAzTFkZbB3C-7qDJsNPIqPCKrlyO06zg3h5M3p3sZhBnGeyjsP2D-W5CMfDpIT9tS
references:
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0107986
- https://qkl.seebug.org/vuldb/ssvid-90452
---

# 乐知行教务系统 /showInfoEdit.do 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1R7AcU85LlBafT-dHmbfTjDHb7rlq81MqePoX35RFnO4fM6yMiFQw5t32HgeAzTFkZbB3C-7qDJsNPIqPCKrlyO06zg3h5M3p3sZhBnGeyjsP2D-W5CMfDpIT9tS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：乐知行教务系统
- **收录日期**：2023-03-22
- **PoC 状态**：Not yet public

## 描述

乐知行教务系统是北京乐知行软件有限公司开发的一套教学考试系统。 乐知行教务系统showInfoEdit.do文件type参数存在SQL注入，攻击者可以直接执行SQL语句，从而控制整个服务器：获取数据、修改数据、删除数据等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0107986
- https://qkl.seebug.org/vuldb/ssvid-90452
