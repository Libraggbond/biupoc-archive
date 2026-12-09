---
title: Apple Safari WebKit 'Node.normalize' 方法远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: apple
product: Apple Safari WebKit
published: '2010-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QH8jA8bh6KdCIKWt0dmzXeNwWMgCta68OnPzxX9K4_1_cVyQ4OGlPLR4BBk0RE0F3_QE2NDped3wwxioXO8XTbMTkji19umNQvGNh-cuKN1i690ocbvveMdlL2Ee1Q
references:
- https://support.apple.com/zh-cn/104167
- https://support.apple.com/en-ie/104165
- https://guide.sonatype.com/vulnerability/CVE-2010-1759
- https://www.secrss.com/articles/56520
- https://www.hkcert.org/tc/security-bulletin/apple-products-remote-code-execution-vulnerability_20230711
- https://nsfocusglobal.com/apple-webkit-remote-code-execution-vulnerability-cvs-2023-37450-notification/
- https://nvd.nist.gov/vuln/detail/CVE-2010-1759
---

# Apple Safari WebKit 'Node.normalize' 方法远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QH8jA8bh6KdCIKWt0dmzXeNwWMgCta68OnPzxX9K4_1_cVyQ4OGlPLR4BBk0RE0F3_QE2NDped3wwxioXO8XTbMTkji19umNQvGNh-cuKN1i690ocbvveMdlL2Ee1Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Apple Safari WebKit
- **收录日期**：2010-06-12
- **PoC 状态**：Not yet public

## 描述

Apple Apple Safari是美国苹果（Apple）公司开发的一款Web浏览器，是Mac OS X和iOS操作系统附带的默认浏览器。 Windows和Mac OS X上运行的Apple Safari的WebKit存在释放后使用漏洞，远程攻击者可利用与Node.normalize方法相关的向量执行任意代码或引发拒绝服务(应用程序崩溃)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.apple.com/zh-cn/104167
- https://support.apple.com/en-ie/104165
- https://guide.sonatype.com/vulnerability/CVE-2010-1759
- https://www.secrss.com/articles/56520
- https://www.hkcert.org/tc/security-bulletin/apple-products-remote-code-execution-vulnerability_20230711
- https://nsfocusglobal.com/apple-webkit-remote-code-execution-vulnerability-cvs-2023-37450-notification/
- https://nvd.nist.gov/vuln/detail/CVE-2010-1759
