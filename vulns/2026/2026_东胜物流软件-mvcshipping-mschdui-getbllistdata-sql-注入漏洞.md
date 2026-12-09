---
title: 东胜物流软件 /MvcShipping/MsChDui/GetBLListData SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2026-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bt_ArWvE2T4d6jhggFWd_CL_d3yarP0Msr_o6-ilDxWEFibyLXosi5Mn4hWM6S-FTCeC1OoTWW_xeiLKtdnBNm4TOSufAKozGEpgkj1N6Dvh0BmOomWlEcQ0WeUor8HImA
references:
- https://www.ddpoc.com/DVB-2026-10911.html
- https://www.ddpoc.com/DVB-2023-5120.html
- https://stemcellsclinical.com/vulnerability?page=3
---

# 东胜物流软件 /MvcShipping/MsChDui/GetBLListData SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bt_ArWvE2T4d6jhggFWd_CL_d3yarP0Msr_o6-ilDxWEFibyLXosi5Mn4hWM6S-FTCeC1OoTWW_xeiLKtdnBNm4TOSufAKozGEpgkj1N6Dvh0BmOomWlEcQ0WeUor8HImA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2026-02-28
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是青岛东胜伟业软件有限公司一款集订单管理、仓库管理、运输管理等多种功能于一体的物流管理软件。东胜物流信息管理系统 MsChDuiController 接口存在sql注入漏洞，未经身份验证的远程攻击者除了可以利用SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10911.html
- https://www.ddpoc.com/DVB-2023-5120.html
- https://stemcellsclinical.com/vulnerability?page=3
