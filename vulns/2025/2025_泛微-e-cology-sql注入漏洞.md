---
title: 泛微 E-cology SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 泛微
product: 泛微E-cology
published: '2025-06-17 15:01:38'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gVJ66LcfS4l_PxSBk0u1mlX9YTaRNlGaDrW9mB4SEshAu1R4_PVXeMx3bnkLHxpwrARffH2pWoZqgA
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-getSqlData-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/653810927
- https://www.cnblogs.com/pursue-security/p/17677306.html
- https://cloud.tencent.com/developer/article/2443506
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology%E6%8E%A5%E5%8F%A3WorkflowServiceXml%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.aliyun.com/product/news/15034
- https://blog.csdn.net/weixin_43981050/article/details/131679936
- https://wxb.fzu.edu.cn/info/1015/1885.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-07886
- https://stack.chaitin.com/vuldb/detail/45c33cdd-ced0-44b5-b067-1ae9e8dcee0f
- https://www.ctfiot.com/83778.html
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/%E6%B3%9B%E5%BE%AE/%E6%B3%9B%E5%BE%AEe-cology%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://download.sangfor.com.cn/d2da6043e3ae4a1bb69f0f5d8d2e73b0.pdf
- https://zhuanlan.zhihu.com/p/625931869
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Cology%20browser.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology-Getdata.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17677217.html
- https://www.secrss.com/articles/56489
- https://www.secevery.com/toBugInfo?id=1660854630030176258
- https://www.linktrust.net/oday/491.html
- https://vulncheck.com/advisories/fanwei-ecology-sql-injection
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-09903
---

# 泛微 E-cology SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gVJ66LcfS4l_PxSBk0u1mlX9YTaRNlGaDrW9mB4SEshAu1R4_PVXeMx3bnkLHxpwrARffH2pWoZqgA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-cology
- **收录日期**：2025-06-17 15:01:38
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-getSqlData-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/653810927
- https://www.cnblogs.com/pursue-security/p/17677306.html
- https://cloud.tencent.com/developer/article/2443506
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology%E6%8E%A5%E5%8F%A3WorkflowServiceXml%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.aliyun.com/product/news/15034
- https://blog.csdn.net/weixin_43981050/article/details/131679936
- https://wxb.fzu.edu.cn/info/1015/1885.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-07886
- https://stack.chaitin.com/vuldb/detail/45c33cdd-ced0-44b5-b067-1ae9e8dcee0f
- https://www.ctfiot.com/83778.html
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/%E6%B3%9B%E5%BE%AE/%E6%B3%9B%E5%BE%AEe-cology%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://download.sangfor.com.cn/d2da6043e3ae4a1bb69f0f5d8d2e73b0.pdf
- https://zhuanlan.zhihu.com/p/625931869
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Cology%20browser.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology-Getdata.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17677217.html
- https://www.secrss.com/articles/56489
- https://www.secevery.com/toBugInfo?id=1660854630030176258
- https://www.linktrust.net/oday/491.html
- https://vulncheck.com/advisories/fanwei-ecology-sql-injection
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-09903
