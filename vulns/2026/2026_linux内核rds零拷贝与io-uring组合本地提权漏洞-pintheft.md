---
title: Linux内核RDS零拷贝与io_uring组合本地提权漏洞（PinTheft）
cve: ''
severity: 严重
type: 其他
vendor: ''
product: Linux内核RDS
published: '2026-05-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cPjNn3ekVXPUomtikv9h5iVNgr9bOYavgLe_TnkOXHXmHU1uC9-Zl2C7YDp7vxWj_iifZCHJxgn-DWrPAF3k1_Tavr_6FEXoBr3WAf2JG85fUHnm8QP19dFNSkH6qKcG_tR9
references:
- https://tuxcare.com/blog/cve-pintheft/
- https://blog.cloudlinux.com/pintheft-cloudlinux-platforms-not-affected
- https://securityaffairs.com/192456/security/pintheft-another-linux-privilege-escalation-another-working-exploit-this-time-targeting-arch.html
- https://cybersecuritynews.com/pintheft-linux-vulnerability/
- https://www.penligent.ai/hackinglabs/pintheft-cve-2026-43494-linux/
- https://seclists.org/oss-sec/2026/q2/609
- https://www.openwall.com/lists/oss-security/2026/05/21/2
- https://h5.ifeng.com/c/vivo/v002gC0Kvrrxn29--H9e6I-_ZvapmKxHRhTpNNzo9zKwbxgv0__?isNews=1&showComments=0
- https://openeuler.csdn.net/6a0faf39662f9a54cb763b95.html
- https://finance.sina.com.cn/tech/digi/2026-05-21/doc-inhyrvzm6397950.shtml
---

# Linux内核RDS零拷贝与io_uring组合本地提权漏洞（PinTheft）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cPjNn3ekVXPUomtikv9h5iVNgr9bOYavgLe_TnkOXHXmHU1uC9-Zl2C7YDp7vxWj_iifZCHJxgn-DWrPAF3k1_Tavr_6FEXoBr3WAf2JG85fUHnm8QP19dFNSkH6qKcG_tR9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Linux内核RDS
- **收录日期**：2026-05-20
- **PoC 状态**：Not yet public

## 描述

该漏洞利用Linux内核RDS（Reliable DatagramSockets）零拷贝发送路径中的双重释放（double-free）缺陷，结合io_uring固定缓冲区机制，可将引用计数漏洞转化为页缓存覆盖，最终实现本地普通用户到root的权限提升。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://tuxcare.com/blog/cve-pintheft/
- https://blog.cloudlinux.com/pintheft-cloudlinux-platforms-not-affected
- https://securityaffairs.com/192456/security/pintheft-another-linux-privilege-escalation-another-working-exploit-this-time-targeting-arch.html
- https://cybersecuritynews.com/pintheft-linux-vulnerability/
- https://www.penligent.ai/hackinglabs/pintheft-cve-2026-43494-linux/
- https://seclists.org/oss-sec/2026/q2/609
- https://www.openwall.com/lists/oss-security/2026/05/21/2
- https://h5.ifeng.com/c/vivo/v002gC0Kvrrxn29--H9e6I-_ZvapmKxHRhTpNNzo9zKwbxgv0__?isNews=1&showComments=0
- https://openeuler.csdn.net/6a0faf39662f9a54cb763b95.html
- https://finance.sina.com.cn/tech/digi/2026-05-21/doc-inhyrvzm6397950.shtml
