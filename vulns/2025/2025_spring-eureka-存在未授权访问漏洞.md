---
title: spring eureka 存在未授权访问漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: spring
product: spring eureka
published: '2025-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iCmcR8vkqvHfYvh55dLKVBPtL4lbHmMXp1sOZZZAcHsOBdCNmhSvHleG2yli52a3YuBfCMEs96qR0MFc-qp0U0VBbF4
references:
- https://blog.csdn.net/JustDI0209/article/details/134206920
- https://comate.baidu.com/zh/page/mgooqw3hr9v
- https://techzhi.com/60.htm
- https://stack.chaitin.com/techblog/detail/288
- https://developer.baidu.com/article/details/2780028
- https://github.com/spring-cloud/spring-cloud-netflix/issues/3637
- https://cloud.baidu.com/article/2805221
- https://blog.csdn.net/qq_18980147/article/details/128041932
- https://engineering.backbase.com/2023/05/16/hacking-netflix-eureka/
- https://www.cnblogs.com/hei-zi/p/14339945.html
---

# spring eureka 存在未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iCmcR8vkqvHfYvh55dLKVBPtL4lbHmMXp1sOZZZAcHsOBdCNmhSvHleG2yli52a3YuBfCMEs96qR0MFc-qp0U0VBbF4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：spring eureka
- **收录日期**：2025-05-29
- **PoC 状态**：Not yet public

## 描述

spring eureka 存在未授权访问漏洞，攻击者可以利用该漏洞获取微服务敏感信息，未经授权的服务被注册到 EurekaServer，从而对其他服务进行非法访问或攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/JustDI0209/article/details/134206920
- https://comate.baidu.com/zh/page/mgooqw3hr9v
- https://techzhi.com/60.htm
- https://stack.chaitin.com/techblog/detail/288
- https://developer.baidu.com/article/details/2780028
- https://github.com/spring-cloud/spring-cloud-netflix/issues/3637
- https://cloud.baidu.com/article/2805221
- https://blog.csdn.net/qq_18980147/article/details/128041932
- https://engineering.backbase.com/2023/05/16/hacking-netflix-eureka/
- https://www.cnblogs.com/hei-zi/p/14339945.html
