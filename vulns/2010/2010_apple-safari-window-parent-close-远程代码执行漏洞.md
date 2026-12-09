---
title: Apple Safari window.parent.close()远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: apple
product: Apple Safari
published: '2010-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PvB4uRku0z3-uzdHF1hwODwX9w5ZcfSH83vGu8Smgt0R-LpL1S8-_iWJQnV3M1xUVeFEQzPDFqZ5iLhMN3H5_BADUC3mlwLZcj1TYqsXIcX0l_gfYA
references:
- https://www.hkcert.org/tc/security-bulletin/apple-safari-parentclose-code-execution-vulnerability
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:SAFARI:PARENT-CLOSE.html
- https://www.theregister.com/off-prem/2010/05/11/code-execution-bug-found-in-apple-safari/1190549
- http://bbs.micropoint.com.cn/showthread.asp?tid=72958
- https://cve.imfht.com/detail/CVE-2010-1939?lang=en
---

# Apple Safari window.parent.close()远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PvB4uRku0z3-uzdHF1hwODwX9w5ZcfSH83vGu8Smgt0R-LpL1S8-_iWJQnV3M1xUVeFEQzPDFqZ5iLhMN3H5_BADUC3mlwLZcj1TYqsXIcX0l_gfYA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Apple Safari
- **收录日期**：2010-05-14
- **PoC 状态**：Not yet public

## 描述

Apple Apple Safari是美国苹果（Apple）公司开发的一款Web浏览器，是Mac OS X和iOS操作系统附带的默认浏览器。 Windows下运行的Apple Safari存在释放后使用漏洞，远程攻击者可以利用window.open创建特制HTML文档弹出窗口，然后调用父窗口的关闭方法，触发已删除窗口对象的不当处理，并执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hkcert.org/tc/security-bulletin/apple-safari-parentclose-code-execution-vulnerability
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:SAFARI:PARENT-CLOSE.html
- https://www.theregister.com/off-prem/2010/05/11/code-execution-bug-found-in-apple-safari/1190549
- http://bbs.micropoint.com.cn/showthread.asp?tid=72958
- https://cve.imfht.com/detail/CVE-2010-1939?lang=en
