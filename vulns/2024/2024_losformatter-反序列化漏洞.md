---
title: LosFormatter 反序列化漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: ''
product: LosFormatter
published: '2024-10-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Fr4-T8gToL_3jZEebKBYOz0qdwDxLk6jgFZPk91PSZ4LssJpLXn_mGH0s1gdpoKo1UxQylrdx8k
references:
- https://www.cnblogs.com/zpchcbd/p/17267385.html
- https://www.anquanke.com/post/id/176786
- https://github.com/Y4er/dotnet-deserialization
- https://learn.microsoft.com/zh-tw/dotnet/fundamentals/code-analysis/quality-rules/ca2305
- https://rivers.chaitin.cn/blog/cq950ap0lnechd244fa0
- https://geeknb.com/bbs/14371.html
- https://myzxcg.com/2021/11/%E5%88%A9%E7%94%A8.NET-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%81%9A%E6%9D%83%E9%99%90%E7%BB%B4%E6%8C%81/
- https://www.ctfiot.com/63928.html
- https://cloud.tencent.com/developer/article/1944918
- https://blog.csdn.net/u014196376/article/details/92799621
- https://www.anquanke.com/post/id/224769
- https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca2305
- https://cn-sec.com/archives/712405.html
- https://zhuanlan.zhihu.com/p/365126612
- https://blog.csdn.net/redis7keeper/article/details/155157953
---

# LosFormatter 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fr4-T8gToL_3jZEebKBYOz0qdwDxLk6jgFZPk91PSZ4LssJpLXn_mGH0s1gdpoKo1UxQylrdx8k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：LosFormatter
- **收录日期**：2024-10-24
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/zpchcbd/p/17267385.html
- https://www.anquanke.com/post/id/176786
- https://github.com/Y4er/dotnet-deserialization
- https://learn.microsoft.com/zh-tw/dotnet/fundamentals/code-analysis/quality-rules/ca2305
- https://rivers.chaitin.cn/blog/cq950ap0lnechd244fa0
- https://geeknb.com/bbs/14371.html
- https://myzxcg.com/2021/11/%E5%88%A9%E7%94%A8.NET-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%81%9A%E6%9D%83%E9%99%90%E7%BB%B4%E6%8C%81/
- https://www.ctfiot.com/63928.html
- https://cloud.tencent.com/developer/article/1944918
- https://blog.csdn.net/u014196376/article/details/92799621
- https://www.anquanke.com/post/id/224769
- https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca2305
- https://cn-sec.com/archives/712405.html
- https://zhuanlan.zhihu.com/p/365126612
- https://blog.csdn.net/redis7keeper/article/details/155157953
