---
title: Windows VBScript 引擎远程执行代码漏洞
cve: ''
severity: 高危
type: 内存释放后再次引用
vendor: microsoft
product: windows_rt_8.1
published: '2018-12-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BNUnxRXCfRetuMj6kqLdnRlk-3VrCpCzgrsZoNnIYduxf8PzhwxhEBzHjKBg0GveaOuEbwIfY0D3bXjcW2E_HgzR-tU9xpALHtQ
references:
- https://www.anquanke.com/post/id/166581
- https://support.microsoft.com/zh-cn/topic/ms15-019-vbscript-%E8%84%9A%E6%9C%AC%E5%BC%95%E6%93%8E%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-3-%E6%9C%88-10-%E6%97%A5-3599637c-0a26-7e63-69d1-8e916c50df03
- https://www.seqrite.com/zh-CN/blog/cve-2018-8174-windows-vbscript-engine-remote-code-execution-vulnerability/
- https://www.4hou.com/shop/posts/VQK5
- https://itsc.nju.edu.cn/da/2d/c41947a514605/page.htm
- https://idocdown.com/app/articles/blogs/detail/7520
- https://avd.aliyun.com/detail?id=AVD-2018-8174
- https://nvd.nist.gov/vuln/detail/cve-2018-8174
- https://www.anquanke.com/post/id/164493
- https://www.cnblogs.com/tsimfeiwan/p/11990565.html
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2018-8174
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-019
- http://waido.github.io/2019/01/01/CVE-2018-8174%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%8F%8A%E5%86%85%E7%BD%91%E6%B8%97%E9%80%8F%E6%94%BB%E5%87%BB/
---

# Windows VBScript 引擎远程执行代码漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BNUnxRXCfRetuMj6kqLdnRlk-3VrCpCzgrsZoNnIYduxf8PzhwxhEBzHjKBg0GveaOuEbwIfY0D3bXjcW2E_HgzR-tU9xpALHtQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：内存释放后再次引用
- **影响产品**：windows_rt_8.1
- **收录日期**：2018-12-11
- **PoC 状态**：Not yet public

## 描述

Windows VBScript 引擎远程执行代码漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.anquanke.com/post/id/166581
- https://support.microsoft.com/zh-cn/topic/ms15-019-vbscript-%E8%84%9A%E6%9C%AC%E5%BC%95%E6%93%8E%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-3-%E6%9C%88-10-%E6%97%A5-3599637c-0a26-7e63-69d1-8e916c50df03
- https://www.seqrite.com/zh-CN/blog/cve-2018-8174-windows-vbscript-engine-remote-code-execution-vulnerability/
- https://www.4hou.com/shop/posts/VQK5
- https://itsc.nju.edu.cn/da/2d/c41947a514605/page.htm
- https://idocdown.com/app/articles/blogs/detail/7520
- https://avd.aliyun.com/detail?id=AVD-2018-8174
- https://nvd.nist.gov/vuln/detail/cve-2018-8174
- https://www.anquanke.com/post/id/164493
- https://www.cnblogs.com/tsimfeiwan/p/11990565.html
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2018-8174
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-019
- http://waido.github.io/2019/01/01/CVE-2018-8174%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%8F%8A%E5%86%85%E7%BD%91%E6%B8%97%E9%80%8F%E6%94%BB%E5%87%BB/
