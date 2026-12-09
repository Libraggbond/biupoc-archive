---
title: 东胜物流软件 GetAuthorityRange 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流管理软件
published: '2025-12-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s2w-jGJvi_XEY3JDoNmFxLlE8YA8I27d-9mq6aGJqrnzHhmOncViBQ_YRVemk-RYMUZFpdqagdPulId8ze5uEBstK52I8H5cmY3K_OFmrb2BHp6JVA
references:
- https://ddpoc.com/DVB-2025-10511.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://www.gm7.org/archives/32778
- https://zone.ci/secarticles/wx/483432.html
- https://www.gm7.org/archives/27275
---

# 东胜物流软件 GetAuthorityRange 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s2w-jGJvi_XEY3JDoNmFxLlE8YA8I27d-9mq6aGJqrnzHhmOncViBQ_YRVemk-RYMUZFpdqagdPulId8ze5uEBstK52I8H5cmY3K_OFmrb2BHp6JVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流管理软件
- **收录日期**：2025-12-18
- **PoC 状态**：Not yet public

## 描述

青岛东胜伟业软件有限公司东胜物流软件存在SQL注入漏洞，攻击者可利用漏洞获取数据库敏感信息。 攻击者可通过构造恶意请求获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10511.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://www.gm7.org/archives/32778
- https://zone.ci/secarticles/wx/483432.html
- https://www.gm7.org/archives/27275
