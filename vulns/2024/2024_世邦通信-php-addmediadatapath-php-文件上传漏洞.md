---
title: 世邦通信 /php/addmediadatapath.php 文件上传漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 世邦通信
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9PQfPhqBq8IsCpISKi-I2haOYGEN74LcZ81_sGZ1o5cw1KoNOrgnnQ7pOwrMabmyD7I7ia7GFvHIy66U_NHOnv_IqAwGxLq-GHGFve6kdvnh1t_F
references:
- https://www.secevery.com/toBugInfo?id=1862102871606870017
- https://cn-sec.com/archives/3062886.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Faddmediadata.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2024-19281).md
- https://www.secevery.com/toBugInfo?id=1819623707157635074
- https://blog.csdn.net/qq_36618918/article/details/135505868
- https://mdr.skyeye.qianxin.com/forum/share/1537
- https://zhuanlan.zhihu.com/p/690554365
- https://github.com/bmth666/bmth_notes/blob/main/AI%E5%8D%8A%E8%87%AA%E5%8A%A8%E5%8C%96%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1-%E6%9F%90IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9F%EF%BC%88%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91%EF%BC%89.md
---

# 世邦通信 /php/addmediadatapath.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9PQfPhqBq8IsCpISKi-I2haOYGEN74LcZ81_sGZ1o5cw1KoNOrgnnQ7pOwrMabmyD7I7ia7GFvHIy66U_NHOnv_IqAwGxLq-GHGFve6kdvnh1t_F) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：世邦通信
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

&nbsp; &nbsp;世邦通信 SPON IP网络对讲广播系统采用领先的IPAudio技术,将音频信号以数据包形式在局域网和广域网上进行传送,是一套纯数字传输系统。任意文件上传漏洞是一种安全漏洞，通常发生在一个应用程序的文件上传功能不够严格，未能正确验证上传文件的类型和内容。攻击者利用这种漏洞可以上传恶意文件，如后门脚本或者木马，这些文件一旦被上传到服务器，就可以被攻击者远程执行，从而控制或者破坏服务器，窃取数据，或者作为跳板进一步攻击其他系统。&nbsp;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1862102871606870017
- https://cn-sec.com/archives/3062886.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Faddmediadata.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2024-19281).md
- https://www.secevery.com/toBugInfo?id=1819623707157635074
- https://blog.csdn.net/qq_36618918/article/details/135505868
- https://mdr.skyeye.qianxin.com/forum/share/1537
- https://zhuanlan.zhihu.com/p/690554365
- https://github.com/bmth666/bmth_notes/blob/main/AI%E5%8D%8A%E8%87%AA%E5%8A%A8%E5%8C%96%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1-%E6%9F%90IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9F%EF%BC%88%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91%EF%BC%89.md
