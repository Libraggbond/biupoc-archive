---
title: 碧海威 confirm.php 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 碧海威
published: '2023-10-08 11:07:31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3FgfheIH80ONUl6fWLnQZX9edsTyFlajBhiTksA5HOe6pFsnpjUqLD1ytDytNoC8sl4-dwf_EuXv3sKUDyIgljaIo1qZLQL3Mw
references:
- https://www.ddpoc.com/DVB-2021-2726.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A2%A7%E6%B5%B7%E5%A8%81/%E7%A2%A7%E6%B5%B7%E5%A8%81L7%E4%BA%A7%E5%93%81confirm%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43167326/article/details/139956367
- https://cn-sec.com/archives/2904386.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E7%A2%A7%E6%B5%B7%E5%A8%81-L7%E5%A4%9A%E6%AC%BE%E4%BA%A7%E5%93%81-%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2902637.html
- https://cn-sec.com/archives/2898794.html
- https://cn-sec.com/archives/2885759.html
- https://www.secevery.com/toBugInfo?id=1806106637656825857
---

# 碧海威 confirm.php 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3FgfheIH80ONUl6fWLnQZX9edsTyFlajBhiTksA5HOe6pFsnpjUqLD1ytDytNoC8sl4-dwf_EuXv3sKUDyIgljaIo1qZLQL3Mw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：碧海威
- **收录日期**：2023-10-08 11:07:31
- **PoC 状态**：Not yet public

## 描述

碧海威 confirm.php 存在远程命令执行漏洞，攻击者可利用该漏洞获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2726.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A2%A7%E6%B5%B7%E5%A8%81/%E7%A2%A7%E6%B5%B7%E5%A8%81L7%E4%BA%A7%E5%93%81confirm%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43167326/article/details/139956367
- https://cn-sec.com/archives/2904386.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E7%A2%A7%E6%B5%B7%E5%A8%81-L7%E5%A4%9A%E6%AC%BE%E4%BA%A7%E5%93%81-%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2902637.html
- https://cn-sec.com/archives/2898794.html
- https://cn-sec.com/archives/2885759.html
- https://www.secevery.com/toBugInfo?id=1806106637656825857
