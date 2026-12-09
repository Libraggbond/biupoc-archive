---
title: Visual Mining NetCharts Server 任意文件上传漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: ''
product: Visual Mining NetCharts Server
published: '2020-01-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MatDLvjRPPOUtZ0apgh1trszMcXBz0WS76DKcqq72GoAzZbCL6AlsOuEPPWbug33GXmVBJ9c1Km7LoEpqmw5QSxuX9tmGorh_izerO9A-DgX3w
references:
- https://nvd.nist.gov/vuln/detail/CVE-2014-8516
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-2191.html/
- https://www.cve.org/CVERecord?id=CVE-2014-8516
- https://www.zerodayinitiative.com/advisories/ZDI-15-238/
- https://www.zerodayinitiative.com/advisories/ZDI-14-372/
- https://www.checkpoint.com/advisory/cpai-2015-0684/
- https://007software.net/vuln-visual-mining-netcharts-server-cve-2014-8516-arbitrary-file-upload-vulnerability/
- https://www.infosecmatter.com/metasploit-module-library/?mm=exploit/multi/http/visual_mining_netcharts_upload
- https://exchange.xforce.ibmcloud.com/vulnerabilities/98475
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/multi/http/visual_mining_netcharts_upload.rb
---

# Visual Mining NetCharts Server 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MatDLvjRPPOUtZ0apgh1trszMcXBz0WS76DKcqq72GoAzZbCL6AlsOuEPPWbug33GXmVBJ9c1Km7LoEpqmw5QSxuX9tmGorh_izerO9A-DgX3w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：Visual Mining NetCharts Server
- **收录日期**：2020-01-04
- **PoC 状态**：Not yet public

## 描述

Visual Mining NetCharts Server是美国Visual Mining公司的一套数据可视化工具。该工具支持将数据以图表、图形、报告等形式生成。 Visual Mining NetCharts Server中存在任意文件上传漏洞。远程攻击者可利用该漏洞向受影响计算机上传任意文件，在Web服务器进程上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2014-8516
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-2191.html/
- https://www.cve.org/CVERecord?id=CVE-2014-8516
- https://www.zerodayinitiative.com/advisories/ZDI-15-238/
- https://www.zerodayinitiative.com/advisories/ZDI-14-372/
- https://www.checkpoint.com/advisory/cpai-2015-0684/
- https://007software.net/vuln-visual-mining-netcharts-server-cve-2014-8516-arbitrary-file-upload-vulnerability/
- https://www.infosecmatter.com/metasploit-module-library/?mm=exploit/multi/http/visual_mining_netcharts_upload
- https://exchange.xforce.ibmcloud.com/vulnerabilities/98475
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/multi/http/visual_mining_netcharts_upload.rb
