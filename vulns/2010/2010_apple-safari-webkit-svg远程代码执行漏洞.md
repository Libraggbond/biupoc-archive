---
title: Apple Safari WebKit SVG远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: apple
product: Apple Safari
published: '2010-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-3mpzUdQrczOjgVSZhckXUJfTOeTIwFkcHwsph2O9zKHjwRgAPXjWYqobUWJHO68JlvaOsQvjq91Xr9LfIuMnVyzblfy0Nb5jjQ
references:
- https://www.tenablecloud.cn/plugins/nessus/66000
- https://www.secrss.com/articles/56520
- https://nic.seu.edu.cn/info/1047/1337.htm
- https://support.apple.com/zh-cn/103354
- https://net.jsut.edu.cn/2023/0719/c6061a167399/page.htm
- https://blog.nsfocus.net/apple-webkitcve-2023-37450/
- https://www.cnvd.org.cn/patchInfo/show/707
- https://qkl.seebug.org/vuldb/ssvid-61195
- https://advisories.checkpoint.com/defense/advisories/public/2011/cpai-2011-477.html/
- https://www.exploit-db.com/exploits/17575
- https://www.tenable.com/plugins/nessus/66000
- https://www.zerodayinitiative.com/advisories/ZDI-10-142/
- https://www.zerodayinitiative.com/advisories/ZDI-10-141/
---

# Apple Safari WebKit SVG远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-3mpzUdQrczOjgVSZhckXUJfTOeTIwFkcHwsph2O9zKHjwRgAPXjWYqobUWJHO68JlvaOsQvjq91Xr9LfIuMnVyzblfy0Nb5jjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Apple Safari
- **收录日期**：2010-06-12
- **PoC 状态**：Not yet public

## 描述

Apple Apple Safari是美国苹果（Apple）公司开发的一款Web浏览器，是Mac OS X和iOS操作系统附带的默认浏览器。 Windows和Mac OS X上运行的Apple Safari的WebKit存在漏洞，远程攻击者可利用带有嵌套use元素的SVG文件执行任意代码或引发拒绝服务(内存破坏及应用程序崩溃)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/nessus/66000
- https://www.secrss.com/articles/56520
- https://nic.seu.edu.cn/info/1047/1337.htm
- https://support.apple.com/zh-cn/103354
- https://net.jsut.edu.cn/2023/0719/c6061a167399/page.htm
- https://blog.nsfocus.net/apple-webkitcve-2023-37450/
- https://www.cnvd.org.cn/patchInfo/show/707
- https://qkl.seebug.org/vuldb/ssvid-61195
- https://advisories.checkpoint.com/defense/advisories/public/2011/cpai-2011-477.html/
- https://www.exploit-db.com/exploits/17575
- https://www.tenable.com/plugins/nessus/66000
- https://www.zerodayinitiative.com/advisories/ZDI-10-142/
- https://www.zerodayinitiative.com/advisories/ZDI-10-141/
