---
title: Ivanti Endpoint Manager Mobile 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ivanti
product: Ivanti Endpoint Manager
published: '2025-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hFgwJrAWyPnK_aTsq7ZvnxjkLtJ8C3c4XN-XAfu_g7QQrbOIi8CDKKzhQZFKA9ckmFxHpOVSsq5JN1_RJd6qCQFD_75WggonrWhKoPXzMbSvew
references:
- https://www.anquanke.com/post/id/307365
- https://www.cnblogs.com/mhtsec/p/19566043
- https://www.ddpoc.com/DVB-2025-9168.html
- https://projectdiscovery.io/blog/ivanti-remote-code-execution
- https://www.secrss.com/articles/78714
- https://cloud.tencent.com/developer/article/2574713
- https://www.sohu.com/a/895189323_122396381
- https://www.exploit-db.com/exploits/52421
- https://blog.eclecticiq.com/china-nexus-threat-actor-actively-exploiting-ivanti-endpoint-manager-mobile-cve-2025-4428-vulnerability
- https://www.tenable.com/blog/cve-2025-4427-cve-2025-4428-ivanti-endpoint-manager-mobile-epmm-remote-code-execution
- https://www.rapid7.com/blog/post/2025/05/16/etr-ivanti-epmm-exploit-chain-exploited-in-the-wild/
- https://thehackernews.com/2025/05/ivanti-patches-epmm-vulnerabilities.html
- https://forums.ivanti.com/s/article/Security-Advisory-Ivanti-Endpoint-Manager-Mobile-EPMM?language=en_US
- https://hub.ivanti.com/s/article/Analysis-Guidance-Ivanti-Endpoint-Manager-Mobile-EPMM-CVE-2026-1281-CVE-2026-1340
- https://unit42.paloaltonetworks.com/ivanti-cve-2026-1281-cve-2026-1340/
---

# Ivanti Endpoint Manager Mobile 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hFgwJrAWyPnK_aTsq7ZvnxjkLtJ8C3c4XN-XAfu_g7QQrbOIi8CDKKzhQZFKA9ckmFxHpOVSsq5JN1_RJd6qCQFD_75WggonrWhKoPXzMbSvew) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Ivanti Endpoint Manager
- **收录日期**：2025-05-16
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.anquanke.com/post/id/307365
- https://www.cnblogs.com/mhtsec/p/19566043
- https://www.ddpoc.com/DVB-2025-9168.html
- https://projectdiscovery.io/blog/ivanti-remote-code-execution
- https://www.secrss.com/articles/78714
- https://cloud.tencent.com/developer/article/2574713
- https://www.sohu.com/a/895189323_122396381
- https://www.exploit-db.com/exploits/52421
- https://blog.eclecticiq.com/china-nexus-threat-actor-actively-exploiting-ivanti-endpoint-manager-mobile-cve-2025-4428-vulnerability
- https://www.tenable.com/blog/cve-2025-4427-cve-2025-4428-ivanti-endpoint-manager-mobile-epmm-remote-code-execution
- https://www.rapid7.com/blog/post/2025/05/16/etr-ivanti-epmm-exploit-chain-exploited-in-the-wild/
- https://thehackernews.com/2025/05/ivanti-patches-epmm-vulnerabilities.html
- https://forums.ivanti.com/s/article/Security-Advisory-Ivanti-Endpoint-Manager-Mobile-EPMM?language=en_US
- https://hub.ivanti.com/s/article/Analysis-Guidance-Ivanti-Endpoint-Manager-Mobile-EPMM-CVE-2026-1281-CVE-2026-1340
- https://unit42.paloaltonetworks.com/ivanti-cve-2026-1281-cve-2026-1340/
