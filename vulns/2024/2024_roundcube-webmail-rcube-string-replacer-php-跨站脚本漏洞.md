---
title: Roundcube Webmail rcube_string_replacer.php 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: roundcube
product: Roundcube Webmail
published: '2024-02-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CtDnRIZZ9hJJ7p850a-M8rgXEuXita4Hy-fJOVBoaFhjoDmxbLPtSu0bBXWUlFI3Yj3rGMVerN5Tq5rFaC6XyZv5jVF0cXcqs1GAtCNOUU37_71wVg
references: []
---

# Roundcube Webmail rcube_string_replacer.php 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CtDnRIZZ9hJJ7p850a-M8rgXEuXita4Hy-fJOVBoaFhjoDmxbLPtSu0bBXWUlFI3Yj3rGMVerN5Tq5rFaC6XyZv5jVF0cXcqs1GAtCNOUU37_71wVg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Roundcube Webmail
- **收录日期**：2024-02-29
- **PoC 状态**：Not yet public

## 描述

Roundcube Webmail存在跨站脚本漏洞。此漏洞是由于rcube_string_replacer.php对于接收到的消息缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
