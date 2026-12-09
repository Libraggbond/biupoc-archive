---
title: OpenWrt Attended SysUpgrade 命令注入漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: OpenWrt
published: '2024-12-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lR3FlNqmh4Ap-A5rY0F09uE-5u8J7Tku8GZderh_b7IKSpHkjezdJWki-TMrKxXwlltfGi1Ms5neZMib0ag4pTOrl3RgOyoiAQ
references:
- https://www.secrss.com/articles/73328
- https://stack.chaitin.com/vuldb/detail/d703ce81-86c7-4e2c-9eb2-1a2f530ff7cc
- https://www.venustech.com.cn/new_type/aqtg/20241210/28187.html
- https://cn-sec.com/archives/3491714.html
- https://flatt.tech/research/posts/compromising-openwrt-supply-chain-sha256-collision/
- https://openwrt.org/advisory/2024-12-06
- https://lists.openwrt.org/pipermail/openwrt-announce/2024-December/000061.html
- https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2024-144/
- https://finance.sina.com.cn/tech/digi/2024-12-11/doc-inczafmv0862602.shtml
- https://www.ithome.com.tw/news/166470
---

# OpenWrt Attended SysUpgrade 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lR3FlNqmh4Ap-A5rY0F09uE-5u8J7Tku8GZderh_b7IKSpHkjezdJWki-TMrKxXwlltfGi1Ms5neZMib0ag4pTOrl3RgOyoiAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：OpenWrt
- **收录日期**：2024-12-10
- **PoC 状态**：Not yet public

## 描述

OpenWrt 的 Attended SysUpgrade（ASU）服务中存在命令注入漏洞和弱哈希漏洞。该命令注入漏洞源于 Imagebuilder 在构建过程中未能正确处理用户提供的软件包名称，导致攻击者可以将任意命令注入构建过程，生成恶意固件镜像。同时，由于 SHA-256 哈希被截断至12个字符，降低了哈希的复杂性，增加了哈希碰撞的可能性，使得攻击者可以利用哈希碰撞技术用恶意镜像覆盖合法缓存镜像，从而影响已交付版本的完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/73328
- https://stack.chaitin.com/vuldb/detail/d703ce81-86c7-4e2c-9eb2-1a2f530ff7cc
- https://www.venustech.com.cn/new_type/aqtg/20241210/28187.html
- https://cn-sec.com/archives/3491714.html
- https://flatt.tech/research/posts/compromising-openwrt-supply-chain-sha256-collision/
- https://openwrt.org/advisory/2024-12-06
- https://lists.openwrt.org/pipermail/openwrt-announce/2024-December/000061.html
- https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2024-144/
- https://finance.sina.com.cn/tech/digi/2024-12-11/doc-inczafmv0862602.shtml
- https://www.ithome.com.tw/news/166470
