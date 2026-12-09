---
title: Eclipse Jetty %2e 绕过读取 web.xml 文件漏洞
cve: ''
severity: 中危
type: 其他
vendor: eclipse
product: Jetty
published: '2021-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GCtxhki3IRbCvzbWdR2LUCTC6QGwoCHTjnMorFZUL0ape_Zy6yuD2ibQ8ZE3y1yKjvLD_t13OUJdcjYdZbXRHp-IxI6kqem5IDDZX3w9
references:
- https://github.com/eclipse/jetty.project/security/advisories/GHSA-v7ff-8wcx-gmc5
- https://nvd.nist.gov/vuln/detail/CVE-2021-28164
- https://github.com/vulhub/vulhub/blob/master/jetty/CVE-2021-28164/README.zh-cn.md
- https://www.sentinelone.com/vulnerability-database/cve-2021-34429/
- https://cangqingzhe.github.io/2021/06/11/jetty%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://blog.csdn.net/m0_65150886/article/details/135293095
- https://www.0ling.net/2022/12/13/Jetty%E5%B8%B8%E8%A7%81%E5%88%A9%E7%94%A8%E6%96%B9%E5%BC%8F/
- https://cloud.tencent.com/developer/article/1865616
- https://github.com/ZpeakY/Vulhub-Reproduce/blob/master/Jetty%20WEB-INF%20%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E%20CVE-2021-34429.md
- https://nvd.nist.gov/vuln/detail/CVE-2021-34429
---

# Eclipse Jetty %2e 绕过读取 web.xml 文件漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GCtxhki3IRbCvzbWdR2LUCTC6QGwoCHTjnMorFZUL0ape_Zy6yuD2ibQ8ZE3y1yKjvLD_t13OUJdcjYdZbXRHp-IxI6kqem5IDDZX3w9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Jetty
- **收录日期**：2021-04-01
- **PoC 状态**：Not yet public

## 描述

Eclipse Jetty是Eclipse基金会的一个开源的、基于Java的Web服务器和Java Servlet容器。 Eclipse Jetty 9.4.37.v20210219 to 9.4.38.v20210224 存在安全漏洞，该漏洞允许请求的uri包含%2e or %2e%2e访问WEB-INF目录中受保护资源。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eclipse/jetty.project/security/advisories/GHSA-v7ff-8wcx-gmc5
- https://nvd.nist.gov/vuln/detail/CVE-2021-28164
- https://github.com/vulhub/vulhub/blob/master/jetty/CVE-2021-28164/README.zh-cn.md
- https://www.sentinelone.com/vulnerability-database/cve-2021-34429/
- https://cangqingzhe.github.io/2021/06/11/jetty%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://blog.csdn.net/m0_65150886/article/details/135293095
- https://www.0ling.net/2022/12/13/Jetty%E5%B8%B8%E8%A7%81%E5%88%A9%E7%94%A8%E6%96%B9%E5%BC%8F/
- https://cloud.tencent.com/developer/article/1865616
- https://github.com/ZpeakY/Vulhub-Reproduce/blob/master/Jetty%20WEB-INF%20%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E%20CVE-2021-34429.md
- https://nvd.nist.gov/vuln/detail/CVE-2021-34429
