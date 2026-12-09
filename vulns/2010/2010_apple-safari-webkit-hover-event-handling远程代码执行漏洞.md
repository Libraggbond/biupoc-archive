---
title: Apple Safari WebKit Hover Event Handling远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: apple
product: Apple Safari
published: '2010-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5T-_LuAoF3Yu84iRHMpvm3dkyozOH3h99tZW8GRlNfdRANn5ojyMizk9QU_SGYtNc0lrQd0hmZkCAXq3nJ2hYAw8xAWoNBpnb8EzpKQvBnfP1H3IrijNwQQ
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-4259
- https://cve.imfht.com/detail/CVE-2010-1412
- http://202.112.51.190:8080/vulns/2390?view=os
- https://www.cnvd.org.cn/flaw/flawListByManu/56440?max=20&offset=20
- https://support.apple.com/en-ie/104165
---

# Apple Safari WebKit Hover Event Handling远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5T-_LuAoF3Yu84iRHMpvm3dkyozOH3h99tZW8GRlNfdRANn5ojyMizk9QU_SGYtNc0lrQd0hmZkCAXq3nJ2hYAw8xAWoNBpnb8EzpKQvBnfP1H3IrijNwQQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Apple Safari
- **收录日期**：2010-06-12
- **PoC 状态**：Not yet public

## 描述

Apple Apple Safari是美国苹果（Apple）公司开发的一款Web浏览器，是Mac OS X和iOS操作系统附带的默认浏览器。 Windows和Mac OS X上运行的Apple Safari的WebKit存在释放后使用漏洞，远程攻击者可利用与hover事件相关的向量执行任意代码或引发拒绝服务(内存破坏及应用程序崩溃)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2010-4259
- https://cve.imfht.com/detail/CVE-2010-1412
- http://202.112.51.190:8080/vulns/2390?view=os
- https://www.cnvd.org.cn/flaw/flawListByManu/56440?max=20&offset=20
- https://support.apple.com/en-ie/104165
