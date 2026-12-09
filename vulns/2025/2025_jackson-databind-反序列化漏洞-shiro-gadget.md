---
title: jackson-databind 反序列化漏洞（shiro gadget）
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: apache
product: jackson-databind
published: '2025-01-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s230yvcqcs3cKlsOte-6d2dzGDWVB7cPzMJzc-USg42F_onObbc-OJzAgVx-3fnZbu4F_GQC5zKaCmGI7TEU-8TfA7o_4t755rEDUj4j9rQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/Jackson-databind-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E-CVE-2017-7525+CVE-2017-17485.md
- https://www.cnblogs.com/potatso/p/12510866.html
- https://zhuanlan.zhihu.com/p/1923706452289225199
- https://www.anquanke.com/post/id/182695
- https://cloud.tencent.com/developer/article/1601977
- https://cert.360.cn/warning/detail?id=784f7badbb98574e17a1786d12c78675
- https://github.com/FasterXML/jackson-databind/blob/master/src/main/java/com/fasterxml/jackson/databind/jsontype/impl/SubTypeValidator.java
---

# jackson-databind 反序列化漏洞（shiro gadget）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s230yvcqcs3cKlsOte-6d2dzGDWVB7cPzMJzc-USg42F_onObbc-OJzAgVx-3fnZbu4F_GQC5zKaCmGI7TEU-8TfA7o_4t755rEDUj4j9rQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：jackson-databind
- **收录日期**：2025-01-07
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/Jackson-databind-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E-CVE-2017-7525+CVE-2017-17485.md
- https://www.cnblogs.com/potatso/p/12510866.html
- https://zhuanlan.zhihu.com/p/1923706452289225199
- https://www.anquanke.com/post/id/182695
- https://cloud.tencent.com/developer/article/1601977
- https://cert.360.cn/warning/detail?id=784f7badbb98574e17a1786d12c78675
- https://github.com/FasterXML/jackson-databind/blob/master/src/main/java/com/fasterxml/jackson/databind/jsontype/impl/SubTypeValidator.java
