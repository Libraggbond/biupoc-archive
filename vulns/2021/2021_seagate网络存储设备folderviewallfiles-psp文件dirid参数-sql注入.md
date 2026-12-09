---
title: seagate网络存储设备folderViewAllFiles.psp文件dirid参数-SQL注入
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: seagate
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/79ptz2SHmhGupXOLHQZVDUZrFyhtce0vKR2ELAIfI17KPMN915kwqdnLWFl78Dp3tns9CpSGI1wla5KX8SdczaAnlHjOGPLgfvduP9E_a8jDg-Ey-1h9Xy7J64IWhZXdny6vZEg
references:
- https://www.ddpoc.com/DVB-2021-575.html
---

# seagate网络存储设备folderViewAllFiles.psp文件dirid参数-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/79ptz2SHmhGupXOLHQZVDUZrFyhtce0vKR2ELAIfI17KPMN915kwqdnLWFl78Dp3tns9CpSGI1wla5KX8SdczaAnlHjOGPLgfvduP9E_a8jDg-Ey-1h9Xy7J64IWhZXdny6vZEg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：seagate
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】seagate网络存储设备 【漏洞描述】 Seagate PersonalCloud是一种网络连接存储设备（NAS）。用于管理NAS的Web应用程序受到各种未授权的信息泄露漏洞的影响。当设备配置为信任任何CORS源时，可通过本地域名直接访问。因此，任何人都可以访问此用户敏感信息。 这些信息可用于进行更有针对性的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-575.html
