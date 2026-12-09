---
title: 三汇SMG 网关管理软件 9-13pcap.php 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 三汇SMG网关管理软件
published: '2025-04-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5dl21sXcNRLNebAGLToDXprA39hGB6bQsMqG65qpiRDFASb9tq9m9zeUw1qEh-Sp9Jo8DdQs8fVw1U1YZqV9KxX5VCFB2EW6W2Ecpf56OdNaAtNeAIHOGSDJMOZR
references:
- https://www.ddpoc.com/DVB-2025-9033.html
- https://www.secevery.com/toBugInfo?id=1909184233920577538
- https://mrxn.net/jswz/synway-9-13pcap-rce.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%89%E6%B1%87SMG-%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6-down.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/synway-down-fileread.html
- https://www.ddpoc.com/DVB-2023-5687.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/record/202504
---

# 三汇SMG 网关管理软件 9-13pcap.php 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5dl21sXcNRLNebAGLToDXprA39hGB6bQsMqG65qpiRDFASb9tq9m9zeUw1qEh-Sp9Jo8DdQs8fVw1U1YZqV9KxX5VCFB2EW6W2Ecpf56OdNaAtNeAIHOGSDJMOZR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：三汇SMG网关管理软件
- **收录日期**：2025-04-07
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9033.html
- https://www.secevery.com/toBugInfo?id=1909184233920577538
- https://mrxn.net/jswz/synway-9-13pcap-rce.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%89%E6%B1%87SMG-%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6-down.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/synway-down-fileread.html
- https://www.ddpoc.com/DVB-2023-5687.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/record/202504
