---
title: TamronOS IPTV系统 detect 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: TamronOS
published: '2023-10-13 13:08:25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KMd5Ad7QGEvIwkeBNgKMVw578ttRQhdRv-zmDYdkTaC6Xi0ob8IgOcLe2kJDWasn1DsjCn3MTvObDt1KJzX_RNN4wg-Uj2IC9GEFJAKB
references:
- https://www.ddpoc.com/DVB-2021-2515.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-46257
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/webapp/TamronOS-IPTV%E7%B3%BB%E7%BB%9F-ping-%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/Jietewang/article/details/122095631
- https://www.saury.net/2383.html
- https://www.ddpoc.com/DVB-2023-5260.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/TamronOS%20IPTV%E7%B3%BB%E7%BB%9F%20submit%20%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%88%9B%E5%BB%BA%E6%BC%8F%E6%B4%9E.md
- https://www.vulncheck.com/advisories/tamronos-iptv-command-injection-via-api-ping-rce
- https://advisories.checkpoint.com/defense/advisories/public/2023/cpai-2023-0497.html
- https://github.com/emadshanab/goby-poc/blob/main/TamronOS-IPTV-ping-RCE.json
---

# TamronOS IPTV系统 detect 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KMd5Ad7QGEvIwkeBNgKMVw578ttRQhdRv-zmDYdkTaC6Xi0ob8IgOcLe2kJDWasn1DsjCn3MTvObDt1KJzX_RNN4wg-Uj2IC9GEFJAKB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：TamronOS
- **收录日期**：2023-10-13 13:08:25
- **PoC 状态**：Not yet public

## 描述

TamronOS是中国腾龙（TamronOS）公司的一个 IPTV 系统。 TamronOS 存在操作系统命令注入漏洞，该漏洞源于对参数ip的错误操作导致操作系统命令注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2515.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-46257
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/webapp/TamronOS-IPTV%E7%B3%BB%E7%BB%9F-ping-%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/Jietewang/article/details/122095631
- https://www.saury.net/2383.html
- https://www.ddpoc.com/DVB-2023-5260.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/TamronOS%20IPTV%E7%B3%BB%E7%BB%9F%20submit%20%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%88%9B%E5%BB%BA%E6%BC%8F%E6%B4%9E.md
- https://www.vulncheck.com/advisories/tamronos-iptv-command-injection-via-api-ping-rce
- https://advisories.checkpoint.com/defense/advisories/public/2023/cpai-2023-0497.html
- https://github.com/emadshanab/goby-poc/blob/main/TamronOS-IPTV-ping-RCE.json
