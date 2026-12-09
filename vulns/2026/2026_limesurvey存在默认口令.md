---
title: LimeSurvey存在默认口令
cve: ''
severity: 高危
type: 弱口令
vendor: limesurvey
product: LimeSurvey
published: '2026-03-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QkOwAPR_XA_L0KBCpFFk5fq5Psf-4ohzwPk_YoEXTpOpFQkGUx5alNGaPhU9y23O8KymEdW82Q
references:
- https://www.ddpoc.com/DVB-2026-11018.html
- https://s4e.io/tools/limesurvey-default-admin-credentials-scanner
- https://github.com/LimeSurvey/LimeSurvey/blob/master/application/config/config-defaults.php
- https://forums.limesurvey.org/forum/installation-a-update-issues/97899-admin-password
- https://www.limesurvey.org/manual/General_FAQ
- https://forums.limesurvey.org/forum/installation-a-update-issues/111671-admin-password
- https://www.momosec.cn/vulnerability
- https://help.limesurvey.org/portal/en/kb/articles/i-forgot-my-admin-password-how-do-i-reset-it
---

# LimeSurvey存在默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QkOwAPR_XA_L0KBCpFFk5fq5Psf-4ohzwPk_YoEXTpOpFQkGUx5alNGaPhU9y23O8KymEdW82Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：LimeSurvey
- **收录日期**：2026-03-25
- **PoC 状态**：Not yet public

## 描述

LimeSurvey存在默认口令，攻击者可以登录后台进行敏感操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11018.html
- https://s4e.io/tools/limesurvey-default-admin-credentials-scanner
- https://github.com/LimeSurvey/LimeSurvey/blob/master/application/config/config-defaults.php
- https://forums.limesurvey.org/forum/installation-a-update-issues/97899-admin-password
- https://www.limesurvey.org/manual/General_FAQ
- https://forums.limesurvey.org/forum/installation-a-update-issues/111671-admin-password
- https://www.momosec.cn/vulnerability
- https://help.limesurvey.org/portal/en/kb/articles/i-forgot-my-admin-password-how-do-i-reset-it
