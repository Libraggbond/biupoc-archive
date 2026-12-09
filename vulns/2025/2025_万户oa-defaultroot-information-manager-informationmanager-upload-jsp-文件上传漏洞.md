---
title: 万户OA /defaultroot/information_manager/informationmanager_upload.jsp 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传,两高一弱2025
vendor: 万户
product: 万户OA
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CQl1gU-FwkftW4EH8C6vI0mUUoaJL2P32SZB0ZRXV-Y2noXz8NTi5nH3wITNBGy7jCOosdVAvXpH3dfJZz6XgqXi8dqblSxqKzvvvja8li8RtX_J8p4ff5YW0TjGjw8KQrymrcU
references:
- https://qkl.seebug.org/vuldb/ssvid-91449
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-067391
- https://cn-sec.com/archives/17049.html
- https://github.com/zan8in/pocwiki/blob/main/%E4%B8%87%E6%88%B7OA-upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.zixuephp.com/html/hkgf/2015_04/28356.html
- https://stack.chaitin.com/techblog/detail/180
- https://qkl.seebug.org/appdir/ezOFFICE
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2015-095457
---

# 万户OA /defaultroot/information_manager/informationmanager_upload.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CQl1gU-FwkftW4EH8C6vI0mUUoaJL2P32SZB0ZRXV-Y2noXz8NTi5nH3wITNBGy7jCOosdVAvXpH3dfJZz6XgqXi8dqblSxqKzvvvja8li8RtX_J8p4ff5YW0TjGjw8KQrymrcU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传,两高一弱2025
- **影响产品**：万户OA
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

万户OA是一款广泛应用于企业办公的协同管理系统。该漏洞存在于万户OA的文件上传功能中，攻击者可以通过上传特制的JSP文件，执行恶意代码，从而实现服务器的远程控制，可能导致敏感信息泄露、数据篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-91449
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-067391
- https://cn-sec.com/archives/17049.html
- https://github.com/zan8in/pocwiki/blob/main/%E4%B8%87%E6%88%B7OA-upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.zixuephp.com/html/hkgf/2015_04/28356.html
- https://stack.chaitin.com/techblog/detail/180
- https://qkl.seebug.org/appdir/ezOFFICE
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2015-095457
