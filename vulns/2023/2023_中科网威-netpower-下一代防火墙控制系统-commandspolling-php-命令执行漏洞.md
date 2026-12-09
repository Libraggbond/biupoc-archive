---
title: 中科网威(netpower) 下一代防火墙控制系统 CommandsPolling.php 命令执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: 中科网威netpower
published: '2023-02-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vJl17_PmqrVLbNzev8r21JlJ9dMN_ratN0ivsE5eC2qU2706yvSI2V78qrUGpRHS9Xd2KYEujLPJWzRiNDOaolgZTSpE9LRcIUU_cDVAFUcJiHUjw9bfVmSO6Qzs4H6lKuoj0ee67nf2zKoF0iBc1bzcC6XNPBQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81-NPFW%E9%98%B2%E7%81%AB%E5%A2%99-CommandsPolling.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/webapp/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81%20NPFW%E9%98%B2%E7%81%AB%E5%A2%99%20CommandsPolling.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2021-430.html
- https://comwrg.github.io/1000php/bugs/wooyun-2015-0140998
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81-%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F-download.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://trustcomputing.com.cn/bbs/archiver/?tid-997.html
---

# 中科网威(netpower) 下一代防火墙控制系统 CommandsPolling.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vJl17_PmqrVLbNzev8r21JlJ9dMN_ratN0ivsE5eC2qU2706yvSI2V78qrUGpRHS9Xd2KYEujLPJWzRiNDOaolgZTSpE9LRcIUU_cDVAFUcJiHUjw9bfVmSO6Qzs4H6lKuoj0ee67nf2zKoF0iBc1bzcC6XNPBQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：中科网威netpower
- **收录日期**：2023-02-17
- **PoC 状态**：Not yet public

## 描述

中科网威防火墙(NPFW) /direct/polling/CommandsPolling.php 文件filename参数存在命令执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81-NPFW%E9%98%B2%E7%81%AB%E5%A2%99-CommandsPolling.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/webapp/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81%20NPFW%E9%98%B2%E7%81%AB%E5%A2%99%20CommandsPolling.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2021-430.html
- https://comwrg.github.io/1000php/bugs/wooyun-2015-0140998
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%AD%E7%A7%91%E7%BD%91%E5%A8%81-%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99%E6%8E%A7%E5%88%B6%E7%B3%BB%E7%BB%9F-download.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://trustcomputing.com.cn/bbs/archiver/?tid-997.html
