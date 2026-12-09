---
title: Spring Framework 特定条件下目录遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: vmware
product: Spring Framework
published: '2024-12-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xiR6qfiq85f_1e137PwMT5TDi1qoAW1LqwL013EAVYgWP--n54iwvvtqd5GjvoiiujOE0QO5I1HGPWevycjN615lOS9sXq8StlUAymg
references:
- https://spring.io/security/cve-2024-38816
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/Spring-Framework-%E7%89%B9%E5%AE%9A%E6%9D%A1%E4%BB%B6%E4%B8%8B%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E-CVE-2024-38819.md
- https://avd.aliyun.com/detail?id=AVD-2024-38816
- https://zhuanlan.zhihu.com/p/5483655619
- https://spring.io/security/cve-2024-38819
- https://github.com/jeecgboot/JeecgBoot/issues/9105
- https://stack.chaitin.com/vuldb/detail/acce6299-3949-4b8f-ae2a-c69fb8e16bfd
- https://gitee.com/y_project/RuoYi-Vue/issues/IARQ1T
- https://blog.csdn.net/2509_93956861/article/details/154281358
- https://www.secevery.com/toBugInfo?id=1834529678763520001
---

# Spring Framework 特定条件下目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xiR6qfiq85f_1e137PwMT5TDi1qoAW1LqwL013EAVYgWP--n54iwvvtqd5GjvoiiujOE0QO5I1HGPWevycjN615lOS9sXq8StlUAymg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Spring Framework
- **收录日期**：2024-12-18
- **PoC 状态**：Not yet public

## 描述

Spring框架是 Java 平台的一个开源的全栈应用程序框架和控制反转容器实现。2024年10月，Spring官方发布公告披露 CVE-2024-38819 Spring Framework 特定条件下目录遍历漏洞。该漏洞类似CVE-2024-38816，当Spring通过WebMvc.fn或者WebFlux.fn对外提供静态文件时，攻击者可构造恶意请求遍历读取系统上的文件。影响范围
Spring Framework 5.3.0 - 5.3.40
Spring Framework 6.0.0 - 6.0.24
Spring Framework 6.1.0 - 6.1.13
其他更老或者官方已不支持的版本

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://spring.io/security/cve-2024-38816
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/Spring-Framework-%E7%89%B9%E5%AE%9A%E6%9D%A1%E4%BB%B6%E4%B8%8B%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E-CVE-2024-38819.md
- https://avd.aliyun.com/detail?id=AVD-2024-38816
- https://zhuanlan.zhihu.com/p/5483655619
- https://spring.io/security/cve-2024-38819
- https://github.com/jeecgboot/JeecgBoot/issues/9105
- https://stack.chaitin.com/vuldb/detail/acce6299-3949-4b8f-ae2a-c69fb8e16bfd
- https://gitee.com/y_project/RuoYi-Vue/issues/IARQ1T
- https://blog.csdn.net/2509_93956861/article/details/154281358
- https://www.secevery.com/toBugInfo?id=1834529678763520001
