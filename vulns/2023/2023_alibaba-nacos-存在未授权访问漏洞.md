---
title: Alibaba Nacos 存在未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: alibaba
product: Alibaba Nacos
published: '2023-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hUvtd_fB1XXz4b8rvHSQOoiBsKiUMgBwELwbzrdzn1PFfvEWvnfQvzRMYjAffmuOi-YzrYt_w54G3hQUR6EtCWhOLZY
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/Nacos-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://mvip.tophant.com/detail/1901841548157521920
- https://blog.csdn.net/yinansheng1/article/details/135752707
- https://cloud.tencent.com/developer/article/2070445
- https://www.aliyun.com/sswb/1146251.html
- https://github.com/H4K6/Goby-POC/blob/main/Alibaba%20Nacos%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.json
- https://forum.90sec.com/t/topic/2230
- https://www.gksec.com/nacos_unauthorized.html
- https://www.cnblogs.com/pursue-security/p/17659136.html
- https://nvd.nist.gov/vuln/detail/CVE-2021-29441
- https://www.sentinelone.com/vulnerability-database/cve-2021-29442/
- https://www.acunetix.com/vulnerabilities/web/alibaba-nacos-authentication-bypass-cve-2021-29441/
- https://www.hillstonenet.com/blog/breaking-the-mold-halting-a-hackers-code-ep-12-alibaba-nacos-authentication-bypass/
---

# Alibaba Nacos 存在未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hUvtd_fB1XXz4b8rvHSQOoiBsKiUMgBwELwbzrdzn1PFfvEWvnfQvzRMYjAffmuOi-YzrYt_w54G3hQUR6EtCWhOLZY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Alibaba Nacos
- **收录日期**：2023-10-12
- **PoC 状态**：Not yet public

## 描述

nacos /nacos/v1/auth/users 存在信息泄露，攻击者可以获取用户名、密码等信息Nacos 是阿里巴巴推出来的一个新开源项目，是一个更易于构建云原生应用的动态服务发现、配置管理和服务管理平台。致力于帮助发现、配置和管理微服务。Nacos 提供了一组简单易用的特性集，可以快速实现动态服务发现、服务配置、服务元数据及流量管理。在默认情况下的Nacos 未开启鉴权校验，导致可通过 /auth/users 等接口查看用户信息或创建用户操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/Nacos-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://mvip.tophant.com/detail/1901841548157521920
- https://blog.csdn.net/yinansheng1/article/details/135752707
- https://cloud.tencent.com/developer/article/2070445
- https://www.aliyun.com/sswb/1146251.html
- https://github.com/H4K6/Goby-POC/blob/main/Alibaba%20Nacos%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.json
- https://forum.90sec.com/t/topic/2230
- https://www.gksec.com/nacos_unauthorized.html
- https://www.cnblogs.com/pursue-security/p/17659136.html
- https://nvd.nist.gov/vuln/detail/CVE-2021-29441
- https://www.sentinelone.com/vulnerability-database/cve-2021-29442/
- https://www.acunetix.com/vulnerabilities/web/alibaba-nacos-authentication-bypass-cve-2021-29441/
- https://www.hillstonenet.com/blog/breaking-the-mold-halting-a-hackers-code-ep-12-alibaba-nacos-authentication-bypass/
