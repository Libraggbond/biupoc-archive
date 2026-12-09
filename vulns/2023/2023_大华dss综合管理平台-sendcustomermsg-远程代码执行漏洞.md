---
title: 大华DSS综合管理平台 sendCustomerMsg 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 大华
product: 大华DSS综合管理平台
published: '2023-08-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d-oCh1ZgAskoqV7G3izN65uJUpOJBR4u-gIy8BRU8mwucS59K-PJzOTspwDPV66F1VphXOY29ycqjIn4anLlvTwFhRpKOlzPnySszUOxQ9FBQpdbQRSbbKwWuy00om8
references:
- https://www.lsgx.com.cn/info/tzgg_info/8913.html
- https://cn-sec.com/archives/1951236.html
- https://www.lmboke.com/archives/da-hua-zhi-hui-yuan-qu-zong-he-guan-li-ping-tai-ren-yi-wen-jian-shang-chuan-lou-dong
- https://www.lmboke.com/archives/2024/06
- https://github.com/MInggongK/dahuaExploitGUI
- https://cloud.tencent.cn/developer/article/2430509
- https://github.com/adysec/POC
- https://nebula.wiki/%E6%BC%8F%E6%B4%9E%E5%BA%93/AC/%E5%A4%A7%E5%8D%8E
---

# 大华DSS综合管理平台 sendCustomerMsg 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d-oCh1ZgAskoqV7G3izN65uJUpOJBR4u-gIy8BRU8mwucS59K-PJzOTspwDPV66F1VphXOY29ycqjIn4anLlvTwFhRpKOlzPnySszUOxQ9FBQpdbQRSbbKwWuy00om8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：大华DSS综合管理平台
- **收录日期**：2023-08-16
- **PoC 状态**：Not yet public

## 描述

浙江大华DSS综合管理平台 sendCustomerMsg 存在fastjson反序列化漏洞，可导致远程代码执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.lsgx.com.cn/info/tzgg_info/8913.html
- https://cn-sec.com/archives/1951236.html
- https://www.lmboke.com/archives/da-hua-zhi-hui-yuan-qu-zong-he-guan-li-ping-tai-ren-yi-wen-jian-shang-chuan-lou-dong
- https://www.lmboke.com/archives/2024/06
- https://github.com/MInggongK/dahuaExploitGUI
- https://cloud.tencent.cn/developer/article/2430509
- https://github.com/adysec/POC
- https://nebula.wiki/%E6%BC%8F%E6%B4%9E%E5%BA%93/AC/%E5%A4%A7%E5%8D%8E
