---
title: 同享eHR人力资源管理系统 SFZService.asmx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 同享eHR人力资源管理系统
published: '2024-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UmWAn_Tz-tNg5JrqccEUrTC2y7aYTS89UtHmE_MYP9SUlC93qlhKMH7nwSaEPhs8A-Wg7iu9ygDXmdspvHxi7KNUKMKe4Z-MiYhbChzSsHmRleR18dc44P8c_LQ
references: []
---

# 同享eHR人力资源管理系统 SFZService.asmx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UmWAn_Tz-tNg5JrqccEUrTC2y7aYTS89UtHmE_MYP9SUlC93qlhKMH7nwSaEPhs8A-Wg7iu9ygDXmdspvHxi7KNUKMKe4Z-MiYhbChzSsHmRleR18dc44P8c_LQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：同享eHR人力资源管理系统
- **收录日期**：2024-08-21
- **PoC 状态**：Not yet public

## 描述

同享eHR人力资源管理系统存在SQL注入漏洞。该漏洞出现在 /auth-ui/v1/api/user/token/getToken 路径中，攻击者可以通过注入恶意SQL代码来操纵数据库。在成功利用此漏洞后，攻击者不仅可以读取、修改或删除数据库中的敏感数据，还可能进一步获取数据库服务器的系统权限，执行系统命令，从而对整个系统造成更广泛的破坏和控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
