---
title: WPS Office 客户端远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: WPS Office
published: '2023-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-IuaP-PwZTTOi0U-mFzUK2XaEhVb50Wxo1tvu2u9e0D-9elilk0TJtFjUBes5ROE0F9MHebeKj1iFwSissQySbeUpS7Gdsw
references:
- https://www.4hou.com/posts/5MWx
- https://www.welivesecurity.com/en/eset-research/analysis-of-two-arbitrary-code-execution-vulnerabilities-affecting-wps-office/
- https://stack.chaitin.com/vuldb/detail/e426ab21-a369-428a-8bde-58cfec54f853
- https://nic.tiangong.edu.cn/2023/0914/c236a87703/page.htm
- http://www.net-security.com.cn/index.php?m=content&c=index&a=show&catid=60&id=780
- https://www.sentinelone.com/vulnerability-database/cve-2024-7262/
- https://thehackernews.com/2024/08/apt-c-60-group-exploit-wps-office-flaw.html
- https://zhuanlan.zhihu.com/p/698742212
- https://github.com/ba0gu0/wps-rce
- https://bbs.kanxue.com/thread-266928.htm
---

# WPS Office 客户端远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-IuaP-PwZTTOi0U-mFzUK2XaEhVb50Wxo1tvu2u9e0D-9elilk0TJtFjUBes5ROE0F9MHebeKj1iFwSissQySbeUpS7Gdsw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：WPS Office
- **收录日期**：2023-08-09
- **PoC 状态**：Not yet public

## 描述

WPS Office存在代码执行漏洞，攻击者利用本漏洞专门构造出恶意文档，受害者打开该文档并执行相应操作后，才会联网从远程服务器下载恶意代码到指定目录并执行，前提是系统当前用户对该目录具备写权限，攻击者进而控制其电脑。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.4hou.com/posts/5MWx
- https://www.welivesecurity.com/en/eset-research/analysis-of-two-arbitrary-code-execution-vulnerabilities-affecting-wps-office/
- https://stack.chaitin.com/vuldb/detail/e426ab21-a369-428a-8bde-58cfec54f853
- https://nic.tiangong.edu.cn/2023/0914/c236a87703/page.htm
- http://www.net-security.com.cn/index.php?m=content&c=index&a=show&catid=60&id=780
- https://www.sentinelone.com/vulnerability-database/cve-2024-7262/
- https://thehackernews.com/2024/08/apt-c-60-group-exploit-wps-office-flaw.html
- https://zhuanlan.zhihu.com/p/698742212
- https://github.com/ba0gu0/wps-rce
- https://bbs.kanxue.com/thread-266928.htm
