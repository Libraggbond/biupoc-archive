---
title: 汉得-HZERO snakeyaml 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: snakeyaml
published: '2025-01-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FFqevPb5j9msgBhScozY6qVAIY697CygCN6frCS25OaZjda7bX8Q3tSgXQFkQzZwpp55NxwDLdjOS-jEuoidD0Jvr_k
references:
- https://www.cnblogs.com/LittleHann/p/17828948.html
- https://y4tacker.github.io/2022/02/08/year/2022/2/SnakeYAML%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%8F%8A%E5%8F%AF%E5%88%A9%E7%94%A8Gadget%E5%88%86%E6%9E%90/
- https://snyk.io/blog/unsafe-deserialization-snakeyaml-java-cve-2022-1471/
- https://www.sentinelone.com/vulnerability-database/cve-2022-1471/
- https://github.com/xuxueli/xxl-job/issues/3715
- https://www.oscs1024.com/hd/MPS-2022-9425
- https://rivers.chaitin.cn/blog/cq957l90lnechd244vd0
- https://www.cnblogs.com/F12-blog/p/18151239
- https://b1ue.cn/archives/407.html
---

# 汉得-HZERO snakeyaml 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FFqevPb5j9msgBhScozY6qVAIY697CygCN6frCS25OaZjda7bX8Q3tSgXQFkQzZwpp55NxwDLdjOS-jEuoidD0Jvr_k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：snakeyaml
- **收录日期**：2025-01-20
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/LittleHann/p/17828948.html
- https://y4tacker.github.io/2022/02/08/year/2022/2/SnakeYAML%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%8F%8A%E5%8F%AF%E5%88%A9%E7%94%A8Gadget%E5%88%86%E6%9E%90/
- https://snyk.io/blog/unsafe-deserialization-snakeyaml-java-cve-2022-1471/
- https://www.sentinelone.com/vulnerability-database/cve-2022-1471/
- https://github.com/xuxueli/xxl-job/issues/3715
- https://www.oscs1024.com/hd/MPS-2022-9425
- https://rivers.chaitin.cn/blog/cq957l90lnechd244vd0
- https://www.cnblogs.com/F12-blog/p/18151239
- https://b1ue.cn/archives/407.html
