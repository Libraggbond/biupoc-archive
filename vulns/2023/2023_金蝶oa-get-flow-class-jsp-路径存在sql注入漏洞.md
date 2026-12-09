---
title: 金蝶OA /get_flow_class.jsp 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金蝶
product: 金蝶OA
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_LMrL-gagcCpI3EHH97BhPpxkAl5mLxCNQACg0SyiDmxu5JK-tIhRZOUzuBx0Np1BECpIb2CXM8yJrs22DlKk-jZJmB4GovbbD4KYir0qRvmniY
references:
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0129554
- https://www.ddpoc.com/DVB-2021-1210.html
- https://www.ddpoc.com/poc/DVB-2021-1194.html
- https://qkl.seebug.org/vuldb/ssvid-92233
- https://qkl.seebug.org/vuldb/ssvid-92086
---

# 金蝶OA /get_flow_class.jsp 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_LMrL-gagcCpI3EHH97BhPpxkAl5mLxCNQACg0SyiDmxu5JK-tIhRZOUzuBx0Np1BECpIb2CXM8yJrs22DlKk-jZJmB4GovbbD4KYir0qRvmniY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金蝶OA
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

Kingdee金蝶OA系统/kingdee/tree/tree/get_flow_class.jsp文件file_type参数sql注入，可造成数据泄露，甚至服务器被入侵

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0129554
- https://www.ddpoc.com/DVB-2021-1210.html
- https://www.ddpoc.com/poc/DVB-2021-1194.html
- https://qkl.seebug.org/vuldb/ssvid-92233
- https://qkl.seebug.org/vuldb/ssvid-92086
