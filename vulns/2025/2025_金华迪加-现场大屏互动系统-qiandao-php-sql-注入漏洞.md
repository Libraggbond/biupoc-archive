---
title: 金华迪加 现场大屏互动系统 qiandao.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: ''
product: 金华迪加 现场大屏互动系统
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2MCmSOVnLzVDjIZ2GWo53EU89DIEI7Ntk4-3BwG2IQ7BrW8OnsTkzLHJCu7l7E5S1BubNNpWdhIS1nfsOjF7MtYywjhC5ErfoDp2nJlgnJTgtCu9xA5cOj-Dk4yv
references:
- https://cn-sec.com/archives/4419198.html
- https://ddpoc.com/DVB-2025-9167.html
- https://ddpoc.com/DVB-2025-9771.html
- https://ddpoc.com/DVB-2025-9770.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/tanjiti/sec_profile/blob/main/README_202508.md
- https://cn-sec.com/archives/tag/qiandao
- https://www.gm7.org/archives/32778
---

# 金华迪加 现场大屏互动系统 qiandao.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2MCmSOVnLzVDjIZ2GWo53EU89DIEI7Ntk4-3BwG2IQ7BrW8OnsTkzLHJCu7l7E5S1BubNNpWdhIS1nfsOjF7MtYywjhC5ErfoDp2nJlgnJTgtCu9xA5cOj-Dk4yv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：金华迪加 现场大屏互动系统
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

金华迪加 现场大屏互动系统 qiandao.php 接口处存在SQL注入漏洞，未授权的攻击者可通过此漏洞获取数据库权限，从而盗取用户数据，造成用户信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4419198.html
- https://ddpoc.com/DVB-2025-9167.html
- https://ddpoc.com/DVB-2025-9771.html
- https://ddpoc.com/DVB-2025-9770.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/tanjiti/sec_profile/blob/main/README_202508.md
- https://cn-sec.com/archives/tag/qiandao
- https://www.gm7.org/archives/32778
