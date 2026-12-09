---
title: DragonByte Technologies vBDownloads for vBulletin 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: vbulletin
product: vBulletin
published: '2018-01-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YDF3u8Q18Opg7_7JMGdmtB7Eov4ISv2BDbIiQZWpEm3tUddT5FF2kbSSmvWbeCnghiMQ26tX7rOFI4q0sKXgGPIe-3tNlBNHNejZq9X9cgkVG2TsalQNfs95xjI
references: []
---

# DragonByte Technologies vBDownloads for vBulletin 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YDF3u8Q18Opg7_7JMGdmtB7Eov4ISv2BDbIiQZWpEm3tUddT5FF2kbSSmvWbeCnghiMQ26tX7rOFI4q0sKXgGPIe-3tNlBNHNejZq9X9cgkVG2TsalQNfs95xjI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：vBulletin
- **收录日期**：2018-01-12
- **PoC 状态**：Not yet public

## 描述

DragonByte Technologies vBDownloads for vBulletin是苏格兰DragonByte Technologies公司的一款用于vBulletin（开源商业Web论坛程序）的下载模块。 DragonByte Technologies vBDownloads for vBulletin 1.3.2及之前的版本中的downloads/actions/editdownload.php文件存在跨站脚本漏洞。远程攻击者可借助‘mirrors[]’参数利用该漏洞注入任意的Web脚本或HTML。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
