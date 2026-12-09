---
title: 用友NC FileParserServlet 远程代码执行漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2023-10-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SGLItEf5MxeHPOhW31_pihQjLiz8kxiM-gGra2Ye3-oJeDxHqA7eR4CcHGGrelJNcOSqUwEYotPTW0NHaLZ5eYCuNL8NPe3TZLBv76Tv
references:
- https://stack.chaitin.com/vuldb/detail/5b30b1cf-24a5-45d8-86a9-b4d17de6910c
- https://www.h3c.com/cn/d_202312/1978823_30003_0.htm
- http://www.nyca.edu.cn/u/cms/szxxzx/file/NCFileParserServlet%20.pdf
- https://stack.chaitin.com/tool/detail/1243
- https://cn-sec.com/archives/2121720.html
- https://cn-sec.com/archives/2128067.html
- https://download.sangfor.com.cn/c1d9085a62c44f6498c2b7a0043f2787.pdf
- https://blog.aabyss.cn/post-174.html
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://lfysec.top/2021/09/10/%E7%94%A8%E5%8F%8BNC%E6%8C%96%E6%8E%98%E7%AC%94%E8%AE%B0/
---

# 用友NC FileParserServlet 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SGLItEf5MxeHPOhW31_pihQjLiz8kxiM-gGra2Ye3-oJeDxHqA7eR4CcHGGrelJNcOSqUwEYotPTW0NHaLZ5eYCuNL8NPe3TZLBv76Tv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2023-10-17
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/5b30b1cf-24a5-45d8-86a9-b4d17de6910c
- https://www.h3c.com/cn/d_202312/1978823_30003_0.htm
- http://www.nyca.edu.cn/u/cms/szxxzx/file/NCFileParserServlet%20.pdf
- https://stack.chaitin.com/tool/detail/1243
- https://cn-sec.com/archives/2121720.html
- https://cn-sec.com/archives/2128067.html
- https://download.sangfor.com.cn/c1d9085a62c44f6498c2b7a0043f2787.pdf
- https://blog.aabyss.cn/post-174.html
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://lfysec.top/2021/09/10/%E7%94%A8%E5%8F%8BNC%E6%8C%96%E6%8E%98%E7%AC%94%E8%AE%B0/
