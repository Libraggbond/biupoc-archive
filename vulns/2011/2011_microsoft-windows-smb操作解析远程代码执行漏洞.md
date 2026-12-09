---
title: Microsoft Windows SMB操作解析远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2011-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V6VKDHaSHoNEeNFa-CLbnsqtIlRSMvjsQ3axtKorGxpay0d7rJ_-g498X9kKTf80RYInZiLG1LwLcKKnmVh8Y2cMUOcgKq5rYOc-SDS4-q8VCEQL
references:
- https://www.cnblogs.com/mrhonest/p/10907127.html
- https://net.cqu.edu.cn/info/1005/1764.htm
- https://bbs.kanxue.com/thread-261315.htm
- https://stack.chaitin.com/vuldb/detail/67c90604-312e-4002-a1ad-372dc6b3b497
- https://www.52pojie.cn/thread-1208267-1-1.html
- https://www.bthcloud.com/cms/notice/146.html
- https://www.h3c.com/cn/d_201710/1038724_30003_0.htm
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2009/ms09-050
- https://xxwl.ncu.edu.cn/info/1005/4459.htm
- https://blog.csdn.net/Jietewang/article/details/105051174
- https://cloud.tencent.com/developer/article/1760139
- https://jiwo.org/ken/detail.php?id=2628
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-0796
- https://support.microsoft.com/en-us/topic/ms10-020-vulnerabilities-in-smb-client-could-allow-remote-code-execution-d720d34d-75d4-7f50-7f0d-f8fc0435379a
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2017/ms17-010
- https://blog.qualys.com/vulnerabilities-threat-research/2020/03/11/microsoft-windows-smbv3-remote-code-execution-vulnerability-cve-2020-0796
---

# Microsoft Windows SMB操作解析远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V6VKDHaSHoNEeNFa-CLbnsqtIlRSMvjsQ3axtKorGxpay0d7rJ_-g498X9kKTf80RYInZiLG1LwLcKKnmVh8Y2cMUOcgKq5rYOc-SDS4-q8VCEQL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2011-04-14
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。 Microsoft Server Message Block (SMB)协议软件处理特制SMB报文时存在未经身份验证的远程代码执行漏洞。利用该漏洞不要求进行身份验证，从而使攻击者通过发送特制的SMB报文到运行Server服务的计算机来利用此漏洞。成功利用此漏洞可完全控制受影响系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/mrhonest/p/10907127.html
- https://net.cqu.edu.cn/info/1005/1764.htm
- https://bbs.kanxue.com/thread-261315.htm
- https://stack.chaitin.com/vuldb/detail/67c90604-312e-4002-a1ad-372dc6b3b497
- https://www.52pojie.cn/thread-1208267-1-1.html
- https://www.bthcloud.com/cms/notice/146.html
- https://www.h3c.com/cn/d_201710/1038724_30003_0.htm
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2009/ms09-050
- https://xxwl.ncu.edu.cn/info/1005/4459.htm
- https://blog.csdn.net/Jietewang/article/details/105051174
- https://cloud.tencent.com/developer/article/1760139
- https://jiwo.org/ken/detail.php?id=2628
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-0796
- https://support.microsoft.com/en-us/topic/ms10-020-vulnerabilities-in-smb-client-could-allow-remote-code-execution-d720d34d-75d4-7f50-7f0d-f8fc0435379a
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2017/ms17-010
- https://blog.qualys.com/vulnerabilities-threat-research/2020/03/11/microsoft-windows-smbv3-remote-code-execution-vulnerability-cve-2020-0796
