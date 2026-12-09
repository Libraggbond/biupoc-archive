---
title: 中科网威(netpower) 下一代防火墙控制系统 download.php 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 中科网威netpower
published: '2022-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lmZaKQ1c0pkTjADtl9mMUkSRyvEMJb5gMr0S2mQLoq6g8J90zIFCdXLE2HDUGpKlQiAyPV_ksjFP30TV4bUcDlkZwa9w-OaAyD2M8u44HMI87u_ajTeUpQllmXDEGgrCE8a0ZKuFawlvwKEWE4OhgdUoY8Devw
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81-%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F-download.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81%20%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F%20download.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-41235
- https://www.ihonker.com/thread-32466-1-1.html
- https://peiqi.wgpsec.org/wiki/webapp/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81%20NPFW%E9%98%B2%E7%81%AB%E5%A2%99%20CommandsPolling.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/emadshanab/Goby-POC4/blob/main/ZhongkeWangwei_Next_generation_firewall_File_read.go
---

# 中科网威(netpower) 下一代防火墙控制系统 download.php 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lmZaKQ1c0pkTjADtl9mMUkSRyvEMJb5gMr0S2mQLoq6g8J90zIFCdXLE2HDUGpKlQiAyPV_ksjFP30TV4bUcDlkZwa9w-OaAyD2M8u44HMI87u_ajTeUpQllmXDEGgrCE8a0ZKuFawlvwKEWE4OhgdUoY8Devw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：中科网威netpower
- **收录日期**：2022-04-26
- **PoC 状态**：Not yet public

## 描述

中科网威 下一代防火墙控制系统 download.php 任意文件读取漏洞, 攻击者通过漏洞可以读取服务器上的文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81-%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F-download.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81%20%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F%20download.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-41235
- https://www.ihonker.com/thread-32466-1-1.html
- https://peiqi.wgpsec.org/wiki/webapp/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81%20NPFW%E9%98%B2%E7%81%AB%E5%A2%99%20CommandsPolling.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/emadshanab/Goby-POC4/blob/main/ZhongkeWangwei_Next_generation_firewall_File_read.go
