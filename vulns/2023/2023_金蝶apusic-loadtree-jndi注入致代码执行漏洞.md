---
title: 金蝶Apusic loadTree JNDI注入致代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: 金蝶
product: 金蝶天燕Apusic应用服务器
published: '2023-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f7hJhi9d8fT_xPVIgPVC-WzgJaUIEItZQUK-Tcp-R0fMD8rfE-hmpXn6EA8Op_j0PlZH97UXESBEwFfL2fR_3zQfoy69mBTduABki43z0q0
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6Apusic%E5%BA%94%E7%94%A8%E6%9C%8D%E5%8A%A1%E5%99%A8loadTree%20JNDI%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/62090
- https://stack.chaitin.com/vuldb/detail/7d937e10-ef13-4b9d-bb3c-d7778e2d12cc
- https://cn-sec.com/archives/2424128.html
- https://cn-sec.com/archives/2328923.html
- https://cn-sec.com/archives/2330173.html
- https://www.hillstonenet.com/subscription-security-services/ips-update-service/3_0_210.html
---

# 金蝶Apusic loadTree JNDI注入致代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f7hJhi9d8fT_xPVIgPVC-WzgJaUIEItZQUK-Tcp-R0fMD8rfE-hmpXn6EA8Op_j0PlZH97UXESBEwFfL2fR_3zQfoy69mBTduABki43z0q0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：金蝶天燕Apusic应用服务器
- **收录日期**：2023-12-19
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6Apusic%E5%BA%94%E7%94%A8%E6%9C%8D%E5%8A%A1%E5%99%A8loadTree%20JNDI%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/62090
- https://stack.chaitin.com/vuldb/detail/7d937e10-ef13-4b9d-bb3c-d7778e2d12cc
- https://cn-sec.com/archives/2424128.html
- https://cn-sec.com/archives/2328923.html
- https://cn-sec.com/archives/2330173.html
- https://www.hillstonenet.com/subscription-security-services/ips-update-service/3_0_210.html
