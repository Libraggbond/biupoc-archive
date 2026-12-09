---
title: 百易云资产管理运营系统 /adminx/user.delete.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: 百易
product: 百易云资产管理运营系统
published: '2025-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VcQkqoITw4lZ7EvnK5weblx6dTXaNIXnWuU2Kc87m5QXczdE6cOCOyzoRvcWLz4H_bI25aubKerEyj85GfuYBQzxZXOtjdaxzDaM0YdsJLFNZgJnSYFQDJGnrU6zLS09ZN6yMz4
references:
- https://www.ddpoc.com/DVB-2025-9598.html
- https://nosec.org/m/share/5895.html
- https://cn-sec.com/archives/4294684.html
- https://ddpoc.com/DVB-2025-9599.html
- https://ddpoc.com/DVB-2025-9493.html
- https://www.ddpoc.com/DVB-2025-9313.html
---

# 百易云资产管理运营系统 /adminx/user.delete.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VcQkqoITw4lZ7EvnK5weblx6dTXaNIXnWuU2Kc87m5QXczdE6cOCOyzoRvcWLz4H_bI25aubKerEyj85GfuYBQzxZXOtjdaxzDaM0YdsJLFNZgJnSYFQDJGnrU6zLS09ZN6yMz4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：百易云资产管理运营系统
- **收录日期**：2025-07-14
- **PoC 状态**：Not yet public

## 描述

百易云资产管理运营系统是一款用于资产管理和运营的综合性软件。系统的 /adminx/user.delete.php 接口存在SQL注入漏洞，攻击者可以通过发送特制的POST请求，利用注入参数执行恶意SQL语句，可能导致数据库信息泄露或权限提升。该漏洞影响资产管理运营系统，可能涉及敏感数据，若系统部署于关键基础设施中，风险较高。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9598.html
- https://nosec.org/m/share/5895.html
- https://cn-sec.com/archives/4294684.html
- https://ddpoc.com/DVB-2025-9599.html
- https://ddpoc.com/DVB-2025-9493.html
- https://www.ddpoc.com/DVB-2025-9313.html
