---
title: 佑友防火墙 index.php 后台命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 佑友防火墙
published: '2024-04-01 21:24:53'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cp2B257dVegnbS3tBeZXdBHyQQd3t66RvompJrhgXBWz431IcLk36xbvJHn5hLLyP_IyY2uLdKT1FhReD_mO9FiQfss4XKPAh33HZqA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99%E5%90%8E%E5%8F%B0%E6%8E%A5%E5%8F%A3maintain%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/loser-time/p/14685734.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99-%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ctfiot.com/78730.html
- https://cn-sec.com/archives/343001.html
- https://cn-sec.com/archives/339386.html
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99%20%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99%20%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/tzwlhack/Vulnerability/blob/main/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99%20%E5%90%8E%E5%8F%B0RCE-%E9%BB%98%E8%AE%A4%E5%8F%A3%E4%BB%A4.md
- https://www.saury.net/1520.html
---

# 佑友防火墙 index.php 后台命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cp2B257dVegnbS3tBeZXdBHyQQd3t66RvompJrhgXBWz431IcLk36xbvJHn5hLLyP_IyY2uLdKT1FhReD_mO9FiQfss4XKPAh33HZqA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：佑友防火墙
- **收录日期**：2024-04-01 21:24:53
- **PoC 状态**：Not yet public

## 描述

佑友防火墙 index.php 后台命令执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99%E5%90%8E%E5%8F%B0%E6%8E%A5%E5%8F%A3maintain%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/loser-time/p/14685734.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99-%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ctfiot.com/78730.html
- https://cn-sec.com/archives/343001.html
- https://cn-sec.com/archives/339386.html
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99%20%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99%20%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/tzwlhack/Vulnerability/blob/main/%E4%BD%91%E5%8F%8B%E9%98%B2%E7%81%AB%E5%A2%99%20%E5%90%8E%E5%8F%B0RCE-%E9%BB%98%E8%AE%A4%E5%8F%A3%E4%BB%A4.md
- https://www.saury.net/1520.html
