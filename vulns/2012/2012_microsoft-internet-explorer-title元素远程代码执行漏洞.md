---
title: Microsoft Internet Explorer Title元素远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Internet Explorer
published: '2012-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c06Hp3TAczY8qWWTpIErr6DkwI5Nina71ltHfqUJXQrcaVntXXwTCXDND-3ZL04v_DHDVE2gHwyAgqHdAt4Nm_FQmk9JLW01QMIl1UFiu_IZ31ryeVfjvZzy
references:
- https://www.zerodayinitiative.com/advisories/ZDI-12-190/
- https://nvd.nist.gov/vuln/detail/CVE-2012-1877
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-037
- https://www.cup.edu.cn/nic/docs/2025-05/6096656069d046ff9bbba3d58f9bcd65.pdf
- https://www.cnblogs.com/Salvere-Safe/p/15140568.html
- https://portal.msrc.microsoft.com/en-us/security-guidance/advisory/ADV200001
- https://www.secrss.com/articles/13961
- https://www.anquanke.com/post/id/200170
- https://cert.360.cn/warning/detail?id=5f9242ea19585dd693f215768c4dfd2f
- https://nvd.nist.gov/vuln/detail/CVE-2020-0674
---

# Microsoft Internet Explorer Title元素远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c06Hp3TAczY8qWWTpIErr6DkwI5Nina71ltHfqUJXQrcaVntXXwTCXDND-3ZL04v_DHDVE2gHwyAgqHdAt4Nm_FQmk9JLW01QMIl1UFiu_IZ31ryeVfjvZzy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2012-06-13
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer是美国微软（Microsoft）公司发布的Windows操作系统中默认捆绑的Web浏览器。 Microsoft Internet Explorer 6至9版本中存在漏洞，该漏洞源于未正确处理内存中的对象。远程攻击者可利用该漏洞通过访问已删除的对象执行任意代码。也称“标题元素更改远程代码执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/ZDI-12-190/
- https://nvd.nist.gov/vuln/detail/CVE-2012-1877
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-037
- https://www.cup.edu.cn/nic/docs/2025-05/6096656069d046ff9bbba3d58f9bcd65.pdf
- https://www.cnblogs.com/Salvere-Safe/p/15140568.html
- https://portal.msrc.microsoft.com/en-us/security-guidance/advisory/ADV200001
- https://www.secrss.com/articles/13961
- https://www.anquanke.com/post/id/200170
- https://cert.360.cn/warning/detail?id=5f9242ea19585dd693f215768c4dfd2f
- https://nvd.nist.gov/vuln/detail/CVE-2020-0674
