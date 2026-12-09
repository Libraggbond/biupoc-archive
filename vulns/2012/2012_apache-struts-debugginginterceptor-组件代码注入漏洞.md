---
title: Apache Struts ‘DebuggingInterceptor’组件代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: apache
product: Apache Struts
published: '2012-01-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3WM_g-99O5PVP6NYOJM1ZfMqZdkpi7PL3XvxiWZw9he5CgjXjpWzlErftOg25B3r_TA8oDEvJLVc6Lvv7JaLsesCKv7_wwL4rrjURVETEnRzzf4_OXjSCJX2IQ
references:
- https://security.zone.ci/aliyun/ali_nvd/211006.html
- https://nvd.nist.gov/vuln/detail/CVE-2012-0394
- https://github.com/advisories/GHSA-hmvj-gc9q-mg9p
- https://www.secrss.com/articles/24780
- https://www.oscs1024.com/hd/MPS-2012-0051
- https://www.javasec.org/java-vuls/Struts/Struts2-1.html
- https://seaii-blog.com/2019/12/29/%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/2019-12-29-Struts2%E6%BC%8F%E6%B4%9E%E8%B0%83%E8%AF%95%E7%AC%94%E8%AE%B0/
- https://avd.aliyun.com/product?prod=struts&page=3
- https://www.tenable.com/plugins/nessus/207697
- http://struts.apache.org/2.x/docs/s2-008.html
---

# Apache Struts ‘DebuggingInterceptor’组件代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3WM_g-99O5PVP6NYOJM1ZfMqZdkpi7PL3XvxiWZw9he5CgjXjpWzlErftOg25B3r_TA8oDEvJLVc6Lvv7JaLsesCKv7_wwL4rrjURVETEnRzzf4_OXjSCJX2IQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Struts
- **收录日期**：2012-01-08
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）软件基金会负责维护的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。 Apache Struts2 2.3.1.1之前版本中的DebuggingInterceptor组件中存在漏洞。当使用开发模式时，远程攻击者可利用该漏洞借助未明向量执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.zone.ci/aliyun/ali_nvd/211006.html
- https://nvd.nist.gov/vuln/detail/CVE-2012-0394
- https://github.com/advisories/GHSA-hmvj-gc9q-mg9p
- https://www.secrss.com/articles/24780
- https://www.oscs1024.com/hd/MPS-2012-0051
- https://www.javasec.org/java-vuls/Struts/Struts2-1.html
- https://seaii-blog.com/2019/12/29/%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/2019-12-29-Struts2%E6%BC%8F%E6%B4%9E%E8%B0%83%E8%AF%95%E7%AC%94%E8%AE%B0/
- https://avd.aliyun.com/product?prod=struts&page=3
- https://www.tenable.com/plugins/nessus/207697
- http://struts.apache.org/2.x/docs/s2-008.html
