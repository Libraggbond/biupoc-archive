---
title: 中科网威下一代防火墙控制系统 download.php 任意文件下载漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 下一代防火墙
published: '2025-01-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PMXP-MKORbADGMAB_pByDu39Zp86qJkiIND8ZnpJBP9_2nKF0jWlkThQ2zgPjlo18kKH0JghEfXFbtEN3fsYpKGi8ksOhdP0e7dNSmXDrk6MMBrK5WX6jICQY0EsLu_eVKmmQ6_mukHSq_c
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81-%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F-download.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81%20%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F%20download.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-41235
- https://cn-sec.com/archives/1788080.html
- https://www.saury.net/1784.html
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/ZhongkeWangwei-fileRead.yaml
- https://www.ihonker.com/thread-32466-1-1.html
---

# 中科网威下一代防火墙控制系统 download.php 任意文件下载漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PMXP-MKORbADGMAB_pByDu39Zp86qJkiIND8ZnpJBP9_2nKF0jWlkThQ2zgPjlo18kKH0JghEfXFbtEN3fsYpKGi8ksOhdP0e7dNSmXDrk6MMBrK5WX6jICQY0EsLu_eVKmmQ6_mukHSq_c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：下一代防火墙
- **收录日期**：2025-01-15
- **PoC 状态**：Not yet public

## 描述

在view/action/download.php 存在任意文件下载漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81-%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F-download.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81%20%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F%20download.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-41235
- https://cn-sec.com/archives/1788080.html
- https://www.saury.net/1784.html
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/ZhongkeWangwei-fileRead.yaml
- https://www.ihonker.com/thread-32466-1-1.html
