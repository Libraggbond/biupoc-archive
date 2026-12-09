---
title: SpringBootCms 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: SpringBootCms
published: '2024-12-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Qb2RaDC6QIkPhRl24iT4GVgFKbUdU7mucpA_GNkpll9oepmrMmySmW5_kiHYU4_Qfo5hNdL4-4E3xZEzX_CFeqw
references:
- https://www.cvedetails.com/cve/CVE-2023-43191/
- https://github.com/advisories/GHSA-j9jm-9v86-98jx
- https://cve.imfht.com/product/SpringBootCMS?lang=en
- https://github.com/LandGrey/SpringBootVulExploit
- https://developer.aliyun.com/article/1338406
- https://zhuanlan.zhihu.com/p/544718278
- https://blog.csdn.net/weixin_44862511/article/details/136742911
- https://www.anquanke.com/post/id/272149
- https://help.aliyun.com/zh/acsg/spring-boot-actuator-unauthorized-access-remote-code-execution-vulnerability
- https://spaceraccoon.dev/remote-code-execution-in-three-acts-chaining-exposed-actuators-and-h2-database
---

# SpringBootCms 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qb2RaDC6QIkPhRl24iT4GVgFKbUdU7mucpA_GNkpll9oepmrMmySmW5_kiHYU4_Qfo5hNdL4-4E3xZEzX_CFeqw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：SpringBootCms
- **收录日期**：2024-12-09
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cvedetails.com/cve/CVE-2023-43191/
- https://github.com/advisories/GHSA-j9jm-9v86-98jx
- https://cve.imfht.com/product/SpringBootCMS?lang=en
- https://github.com/LandGrey/SpringBootVulExploit
- https://developer.aliyun.com/article/1338406
- https://zhuanlan.zhihu.com/p/544718278
- https://blog.csdn.net/weixin_44862511/article/details/136742911
- https://www.anquanke.com/post/id/272149
- https://help.aliyun.com/zh/acsg/spring-boot-actuator-unauthorized-access-remote-code-execution-vulnerability
- https://spaceraccoon.dev/remote-code-execution-in-three-acts-chaining-exposed-actuators-and-h2-database
