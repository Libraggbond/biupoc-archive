---
title: Tenda-路由器 /cgi-bin/DownloadCfg/RouterCfm.jpg 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: Tenda
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dBRoRr36dbkIBK3atEk2xBEFFzveOgyiKi8n4rCCiL0T2-s3EOlIwxIcx4yzVXuV0l54Jkek22FdcGl2BxALHJ_A6Sf0yULWETH1t62BF_B22L7ElS44eD9k5uUj4a_P
references:
- https://github.com/emadshanab/nuclei-templates852/blob/main/Tenda%20%E8%B7%AF%E7%94%B1%E5%99%A8%20DownloadCfg%20%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.yaml
- https://blog.csdn.net/fushuang333/article/details/135608560
- https://cn-sec.com/archives/2453031.html
- https://github.com/adysec/POC/blob/main/wpoc/Tenda/Tenda%E8%B7%AF%E7%94%B1%E5%99%A8%E8%B4%A6%E5%8F%B7%E5%AF%86%E7%A0%81%E6%B3%84%E9%9C%B2.md
- https://blog.csdn.net/m0_46381222/article/details/143284041
- https://blog.csdn.net/zkaqlaoniao/article/details/134800676
- https://cve.imfht.com/poc_detail/cf0787b361d52409c3fc4aebfae672be8865c5bd
- https://nvd.nist.gov/vuln/detail/CVE-2026-30140
- https://mondoo.com/vulnerability-intelligence/vulnerability/CVE-2026-30140
- https://access.redhat.com/security/cve/cve-2026-30140
- https://www.sentinelone.com/vulnerability-database/cve-2026-30140/
- https://vuldb.com/vuln/349853
- https://blog.csdn.net/weixin_68647219/article/details/132021616
---

# Tenda-路由器 /cgi-bin/DownloadCfg/RouterCfm.jpg 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dBRoRr36dbkIBK3atEk2xBEFFzveOgyiKi8n4rCCiL0T2-s3EOlIwxIcx4yzVXuV0l54Jkek22FdcGl2BxALHJ_A6Sf0yULWETH1t62BF_B22L7ElS44eD9k5uUj4a_P) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：Tenda
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

Tenda是一家中国的网络设备制造商，成立于1999年，专注于提供各种网络产品，包括路由器、交换机、无线接入点和网络适配器等。Tenda路由器以其高性价比、易于设置和良好的用户体验而受到消费者的欢迎。Tenda路由器 /cgi-bin/DownloadCfg接口处存在信息泄露漏洞，攻击者可通过此漏洞获取路由器后台账号密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/emadshanab/nuclei-templates852/blob/main/Tenda%20%E8%B7%AF%E7%94%B1%E5%99%A8%20DownloadCfg%20%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.yaml
- https://blog.csdn.net/fushuang333/article/details/135608560
- https://cn-sec.com/archives/2453031.html
- https://github.com/adysec/POC/blob/main/wpoc/Tenda/Tenda%E8%B7%AF%E7%94%B1%E5%99%A8%E8%B4%A6%E5%8F%B7%E5%AF%86%E7%A0%81%E6%B3%84%E9%9C%B2.md
- https://blog.csdn.net/m0_46381222/article/details/143284041
- https://blog.csdn.net/zkaqlaoniao/article/details/134800676
- https://cve.imfht.com/poc_detail/cf0787b361d52409c3fc4aebfae672be8865c5bd
- https://nvd.nist.gov/vuln/detail/CVE-2026-30140
- https://mondoo.com/vulnerability-intelligence/vulnerability/CVE-2026-30140
- https://access.redhat.com/security/cve/cve-2026-30140
- https://www.sentinelone.com/vulnerability-database/cve-2026-30140/
- https://vuldb.com/vuln/349853
- https://blog.csdn.net/weixin_68647219/article/details/132021616
