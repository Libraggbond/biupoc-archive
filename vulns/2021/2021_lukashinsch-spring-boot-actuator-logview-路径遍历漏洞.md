---
title: Lukashinsch Spring Boot Actuator Logview 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: spring
product: Spring Boot Actuator Logview
published: '2021-01-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/74ET_JJ9MO46O6fwTZWqAGFP1ozfskrY2Ryf8g1S5XZEEimAHU6Swwx8EBOtzQjombfCoXKEceBPGdpX3aFW48eYYidr9b9ULfhfIjldCHGMgQPi
references:
- https://zone.ci/aliyun/ali_nvd/105009.html
- https://cloud.tencent.com/developer/article/1926907
- https://blog.csdn.net/qq_44930903/article/details/124409636
- https://zhuanlan.zhihu.com/p/423103491
- https://www.cnblogs.com/Pengj/p/17729309.html
- https://y4er.com/posts/cve-2021-21234-spring-boot-actuator-logview-directory-traversal/
- https://github.com/lukashinsch/spring-boot-actuator-logview/security/advisories/GHSA-p4q6-qxjx-8jgp
- https://nvd.nist.gov/vuln/detail/CVE-2021-21234
- https://qkl.seebug.org/vuldb/ssvid-99396
- https://github.com/Threekiii/Awesome-POC/blob/master/%E5%BC%80%E5%8F%91%E6%A1%86%E6%9E%B6%E6%BC%8F%E6%B4%9E/Spring%20Boot%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%20CVE-2021-21234.md
---

# Lukashinsch Spring Boot Actuator Logview 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/74ET_JJ9MO46O6fwTZWqAGFP1ozfskrY2Ryf8g1S5XZEEimAHU6Swwx8EBOtzQjombfCoXKEceBPGdpX3aFW48eYYidr9b9ULfhfIjldCHGMgQPi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Spring Boot Actuator Logview
- **收录日期**：2021-01-06
- **PoC 状态**：Not yet public

## 描述

Lukashinsch Spring Boot Actuator Logview是Ffay（Lukashinsch）个人开发者的一个为Spring Boot提供通过Web界面查看日志功能的代码库。 spring-boot-actuator-logview 0.2.13之前版本存在路径遍历漏洞，该漏洞源于filename参数未被检查。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/105009.html
- https://cloud.tencent.com/developer/article/1926907
- https://blog.csdn.net/qq_44930903/article/details/124409636
- https://zhuanlan.zhihu.com/p/423103491
- https://www.cnblogs.com/Pengj/p/17729309.html
- https://y4er.com/posts/cve-2021-21234-spring-boot-actuator-logview-directory-traversal/
- https://github.com/lukashinsch/spring-boot-actuator-logview/security/advisories/GHSA-p4q6-qxjx-8jgp
- https://nvd.nist.gov/vuln/detail/CVE-2021-21234
- https://qkl.seebug.org/vuldb/ssvid-99396
- https://github.com/Threekiii/Awesome-POC/blob/master/%E5%BC%80%E5%8F%91%E6%A1%86%E6%9E%B6%E6%BC%8F%E6%B4%9E/Spring%20Boot%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%20CVE-2021-21234.md
