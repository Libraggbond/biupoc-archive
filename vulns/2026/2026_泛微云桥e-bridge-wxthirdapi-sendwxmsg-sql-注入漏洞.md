---
title: 泛微云桥e-Bridge /wxthirdapi/sendWxMsg SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 泛微
product: 泛微云桥e Bridge
published: '2026-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9t7aJi6zHLjLOMOTcJUO8JOfKu2dPJ8NnkULvY70oOKix9kxkRDMU-yZSpqQtJa3xGeziy0ZnK-f6uOfj3SkZlqDAohKIEG0HV1-GMTxVEeQavbTHdY
references:
- https://www.gm7.org/archives/49034
- https://cn-sec.com/archives/5066629.html
- https://security.zone.ci/secarticles/wx/511053.html
- https://www.gm7.org/archives/48984
- https://security.zone.ci/e/tags/?tagname=sendwxmsg%E6%8E%A5%E5%8F%A3
---

# 泛微云桥e-Bridge /wxthirdapi/sendWxMsg SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9t7aJi6zHLjLOMOTcJUO8JOfKu2dPJ8NnkULvY70oOKix9kxkRDMU-yZSpqQtJa3xGeziy0ZnK-f6uOfj3SkZlqDAohKIEG0HV1-GMTxVEeQavbTHdY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：泛微云桥e Bridge
- **收录日期**：2026-03-13
- **PoC 状态**：Not yet public

## 描述

该漏洞是泛微云桥 e-Bridge 的 sendWxMsg 接口存在 SQL 注入漏洞，攻击者可通过构造恶意参数进行 SQL 注入，进而获取数据库敏感信息或提升权限，风险等级为高危。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/49034
- https://cn-sec.com/archives/5066629.html
- https://security.zone.ci/secarticles/wx/511053.html
- https://www.gm7.org/archives/48984
- https://security.zone.ci/e/tags/?tagname=sendwxmsg%E6%8E%A5%E5%8F%A3
