---
title: Mozilla Firefox/Thunderbird/SeaMonkey \'Array.reduceRight()\'远程代码执行漏洞
cve: ''
severity: 低危
type: 远程代码执行
vendor: ''
product: Mozilla Firefox Thunderbird SeaMonkey
published: '1900-01-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SHuGkuJA_OJg4t3dn9-4_E1OmC-kiGDPDnVodgLrOFqLyT5OEOl-kOosz7bL1ayF6yOs2cVoTuQbE4stf-fJMkS44Cv2zO_mzBLT040dsstWIzyEqFYJ80p8btMV8uz8gbZbknXUDSmhuMhht90oVQ
references:
- https://stack.chaitin.com/vuldb/detail/ed8bba1f-c831-4a35-8861-4d3244dd18da
---

# Mozilla Firefox/Thunderbird/SeaMonkey \'Array.reduceRight()\'远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SHuGkuJA_OJg4t3dn9-4_E1OmC-kiGDPDnVodgLrOFqLyT5OEOl-kOosz7bL1ayF6yOs2cVoTuQbE4stf-fJMkS44Cv2zO_mzBLT040dsstWIzyEqFYJ80p8btMV8uz8gbZbknXUDSmhuMhht90oVQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：远程代码执行
- **影响产品**：Mozilla Firefox Thunderbird SeaMonkey
- **收录日期**：1900-01-01
- **PoC 状态**：Not yet public

## 描述

Firefox是一款非常流行的开源WEB浏览器。Thunderbird是一个邮件客户端，支持IMAP、POP邮件协议以及HTML邮件格式。SeaMonkey是开源的Web浏览器、邮件和新闻组客户端、IRC会话客户端和HTML编辑器。Mozilla Firefox，Thunderbird和SeaMonkey中存在远程代码执行漏洞。当处理超大长度的JavaScript数组时，远程攻击者可利用此漏洞在受影响应用程序上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/ed8bba1f-c831-4a35-8861-4d3244dd18da
