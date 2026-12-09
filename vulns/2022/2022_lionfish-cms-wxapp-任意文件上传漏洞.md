---
title: lionfish cms wxapp 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: lionfish cms wxapp
published: '2022-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-EtAhRTw2NUOywFKlVrSZONwvplj9gESMxFSpV4OxQtGtAHC7_FBjvwqR0523vOcPhcOOMbWK_utJye0VqvPYjhOWdYZLg
references:
- https://github.com/Threekiii/Awesome-POC/blob/master/CMS%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS%20wxapp.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.modb.pro/db/75702
- https://github.com/tzwlhack/Vulnerability/blob/main/%E7%8B%AE%E5%AD%90%E9%B1%BC%E7%A4%BE%E5%8C%BA%E5%9B%A2%E8%B4%AD%E7%B3%BB%E7%BB%9F%20wxapp.php%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://wiki.timlzh.com/Qingy-Wiki/Web%E5%AE%89%E5%85%A8/%E7%8B%AE%E5%AD%90%E9%B1%BC%E7%A4%BE%E5%8C%BA%E5%9B%A2%E8%B4%AD%E7%B3%BB%E7%BB%9F/%E7%8B%AE%E5%AD%90%E9%B1%BC%E7%A4%BE%E5%8C%BA%E5%9B%A2%E8%B4%AD%E7%B3%BB%E7%BB%9FCMS%E5%AD%98%E5%9C%A8%E4%B8%A4%E5%A4%84%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BC%E7%A4%BE%E5%8C%BA%E5%9B%A2%E8%B4%AD%E7%B3%BB%E7%BB%9FCMS%E5%AD%98%E5%9C%A8%E4%B8%A4%E5%A4%84%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2021-2463.html
- https://www.saury.net/comprehensive/docs/cms-poc
- https://blog.csdn.net/qq_35938621/article/details/123825394
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-image_upload.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://jiwo.org/ken/detail.php?id=3375
- https://www.cnblogs.com/Domren/articles/19079760
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/CMS%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS%20wxapp.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://www.ddpoc.com/DVB-2021-2691.html
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://github.com/myh0st/scripts/blob/master/lionfish-cms-wxapp-php-upload.py
---

# lionfish cms wxapp 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-EtAhRTw2NUOywFKlVrSZONwvplj9gESMxFSpV4OxQtGtAHC7_FBjvwqR0523vOcPhcOOMbWK_utJye0VqvPYjhOWdYZLg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：lionfish cms wxapp
- **收录日期**：2022-04-26
- **PoC 状态**：Not yet public

## 描述

狮子鱼社区团购系统在wxapp.php存在任意文件上传漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Awesome-POC/blob/master/CMS%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS%20wxapp.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.modb.pro/db/75702
- https://github.com/tzwlhack/Vulnerability/blob/main/%E7%8B%AE%E5%AD%90%E9%B1%BC%E7%A4%BE%E5%8C%BA%E5%9B%A2%E8%B4%AD%E7%B3%BB%E7%BB%9F%20wxapp.php%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://wiki.timlzh.com/Qingy-Wiki/Web%E5%AE%89%E5%85%A8/%E7%8B%AE%E5%AD%90%E9%B1%BC%E7%A4%BE%E5%8C%BA%E5%9B%A2%E8%B4%AD%E7%B3%BB%E7%BB%9F/%E7%8B%AE%E5%AD%90%E9%B1%BC%E7%A4%BE%E5%8C%BA%E5%9B%A2%E8%B4%AD%E7%B3%BB%E7%BB%9FCMS%E5%AD%98%E5%9C%A8%E4%B8%A4%E5%A4%84%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BC%E7%A4%BE%E5%8C%BA%E5%9B%A2%E8%B4%AD%E7%B3%BB%E7%BB%9FCMS%E5%AD%98%E5%9C%A8%E4%B8%A4%E5%A4%84%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2021-2463.html
- https://www.saury.net/comprehensive/docs/cms-poc
- https://blog.csdn.net/qq_35938621/article/details/123825394
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-image_upload.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://jiwo.org/ken/detail.php?id=3375
- https://www.cnblogs.com/Domren/articles/19079760
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/CMS%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS%20wxapp.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://www.ddpoc.com/DVB-2021-2691.html
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://github.com/myh0st/scripts/blob/master/lionfish-cms-wxapp-php-upload.py
