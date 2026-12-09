---
title: D-Tale<3.9.0SSRF漏洞
cve: ''
severity: 中危
type: SSRF
vendor: man-group
product: D-Tale
published: '2024-01-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wz6RNOYGyl3dbHHnKXkUMryqrYmiOy-fP6DGrGJdpTHKSFIqLMMnuJXmqhHTYg
references:
- https://www.ddpoc.com/DVB-2024-6022.html
---

# D-Tale<3.9.0SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wz6RNOYGyl3dbHHnKXkUMryqrYmiOy-fP6DGrGJdpTHKSFIqLMMnuJXmqhHTYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：D-Tale
- **收录日期**：2024-01-25
- **PoC 状态**：Not yet public

## 描述

D-Tale 是 Pandas 数据结构的可视化工具。公开托管 3.9.0 之前的 D-Tale 版本的用户可能容易受到服务器端请求伪造 (SSRF)的攻击，从而使攻击者能够访问服务器上的文件。用户应升级到版本 3.9.0，其中“从 Web 加载”输入默认处于关闭状态。对于 3.9.0之前的版本，唯一的解决方法是仅将 D-Tale 托管给受信任的用户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6022.html
