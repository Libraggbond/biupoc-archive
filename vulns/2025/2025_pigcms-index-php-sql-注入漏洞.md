---
title: PigCMS /index.php SQL 注入漏洞
cve: ''
severity: 高危
type: AI,SQL注入
vendor: ''
product: PigCMS
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/R_KbSL3V0EcFZYNxIVJDembBwWX5_u2dEfviJqwMs2fdLVuUHhd2x36NLf1mJf9XB8g2VF_JqCkF0Zg
references:
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0100388
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2015-0100388
- https://cn-sec.com/archives/76030.html
- https://ddpoc.com/DVB-2025-8995.html
- https://www.saury.net/comprehensive/docs/cms-poc
---

# PigCMS /index.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R_KbSL3V0EcFZYNxIVJDembBwWX5_u2dEfviJqwMs2fdLVuUHhd2x36NLf1mJf9XB8g2VF_JqCkF0Zg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：AI,SQL注入
- **影响产品**：PigCMS
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

PigCms（又称小猪CMS）是一个基于php+mysql的多用户微信营销系统，是国内使用较多、功能强大、性能稳定的多用户微信营销系统。PigCms存在一处前台SQL注入漏洞，攻击者可以通过该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0100388
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2015-0100388
- https://cn-sec.com/archives/76030.html
- https://ddpoc.com/DVB-2025-8995.html
- https://www.saury.net/comprehensive/docs/cms-poc
