---
title: 用友NC linkVoucher SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: 用友
product: 用友NC
published: '2024-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PSleD5PA7U3UeK8wvCieMoh7C37oj04nj_8WkIpnkuSvZZcHS36ys_D9N4_5DLJgSYqCLiacMkH99UURCg
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FlinkVoucher%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/mashiro_hibiki/article/details/144143635
- https://www.sxxdckj.com/cms/a/yong-you-wang-luo-ke-ji-gu-fen-you-xian-gong-si-yong-you-NC-cun-zai-SQL-zhu-ru-lou-dong-CNVD-2024-31573.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-93323
- https://cloud.tencent.com/developer/article/2443503
- https://www.cnblogs.com/spmonkey/p/17550315.html
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://www.ufida168.com/case_detail/3470.html
- https://avd.aliyun.com/detail?id=AVD-2024-1738935
- https://mrxn.net/jswz/yonyou-nc-evalschedule-pkevalset-sqli.html
- https://www.secevery.com/toBugInfo?id=1800764622542905345
- https://www.cnblogs.com/pursue-security/p/17685151.html
- https://www.aqtd.com/nd.jsp?id=5232
- https://nic.oit.edu.cn/info/1038/3771.htm
- https://bbs.decoyit.com/thread-587-1-1.html
- https://cn-sec.com/archives/2772494.html
- https://www.gitlink.org.cn/dnrops/wy876_POC
---

# 用友NC linkVoucher SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PSleD5PA7U3UeK8wvCieMoh7C37oj04nj_8WkIpnkuSvZZcHS36ys_D9N4_5DLJgSYqCLiacMkH99UURCg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：用友NC
- **收录日期**：2024-06-13
- **PoC 状态**：Not yet public

## 描述

用友NC中存在SQL注入漏洞，此漏洞是由于linkVoucher未充分验证用户输入的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FlinkVoucher%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/mashiro_hibiki/article/details/144143635
- https://www.sxxdckj.com/cms/a/yong-you-wang-luo-ke-ji-gu-fen-you-xian-gong-si-yong-you-NC-cun-zai-SQL-zhu-ru-lou-dong-CNVD-2024-31573.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-93323
- https://cloud.tencent.com/developer/article/2443503
- https://www.cnblogs.com/spmonkey/p/17550315.html
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://www.ufida168.com/case_detail/3470.html
- https://avd.aliyun.com/detail?id=AVD-2024-1738935
- https://mrxn.net/jswz/yonyou-nc-evalschedule-pkevalset-sqli.html
- https://www.secevery.com/toBugInfo?id=1800764622542905345
- https://www.cnblogs.com/pursue-security/p/17685151.html
- https://www.aqtd.com/nd.jsp?id=5232
- https://nic.oit.edu.cn/info/1038/3771.htm
- https://bbs.decoyit.com/thread-587-1-1.html
- https://cn-sec.com/archives/2772494.html
- https://www.gitlink.org.cn/dnrops/wy876_POC
